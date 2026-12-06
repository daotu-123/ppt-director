#!/usr/bin/env python3
"""Build a deterministic release zip for ppt-director.

The archive has a top-level ``ppt-director/`` directory and is written to
``dist/ppt-director-<version>.zip`` with a ``.sha256`` sidecar.

By default the working tree must be clean, and ``check_release.py`` must pass.
"""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
PREFIX = "ppt-director"

EXCLUDE_DIRS = {".git", "dist", "__pycache__", ".pytest_cache", ".venv", "venv", "node_modules"}
EXCLUDE_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
EXCLUDE_SUFFIXES = {".pyc", ".pyo"}


def read_version() -> str:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    import re

    match = re.search(r'^version:\s*["\']([^"\']+)["\']\s*$', text, re.M)
    if not match:
        raise SystemExit("SKILL.md: frontmatter version not found")
    return match.group(1)


def git_output(*args: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            capture_output=True,
            check=False,
        )
    except FileNotFoundError:
        return None
    if result.returncode != 0:
        return None
    return result.stdout.decode("utf-8", errors="replace")


def is_excluded(rel_path: str) -> bool:
    path = Path(rel_path)
    if any(part in EXCLUDE_DIRS for part in path.parts):
        return True
    if path.name in EXCLUDE_NAMES:
        return True
    if path.suffix.lower() in EXCLUDE_SUFFIXES:
        return True
    if path.name == ".env" or path.name.startswith(".env."):
        return True
    return False


def git_files(include_untracked: bool) -> list[str] | None:
    args = ["ls-files", "-z"]
    if include_untracked:
        args = ["ls-files", "--cached", "--others", "--exclude-standard", "-z"]
    output = git_output(*args)
    if output is None:
        return None
    files = []
    for item in output.split("\0"):
        if not item:
            continue
        if is_excluded(item):
            continue
        if (ROOT / item).is_file():
            files.append(item)
    return sorted(files)


def walk_files() -> list[str]:
    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel_path = path.relative_to(ROOT).as_posix()
        if is_excluded(rel_path):
            continue
        files.append(rel_path)
    return sorted(files)


def check_clean(allow_dirty: bool) -> None:
    status = git_output("status", "--porcelain")
    if status is None:
        print("[warn] not a git repository; building from the worktree")
        return
    if status.strip() and not allow_dirty:
        raise SystemExit(
            "working tree is dirty; commit first, or pass --allow-dirty for a local dry run"
        )


def run_release_check() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check_release.py")],
        cwd=ROOT,
        text=True,
    )
    if result.returncode != 0:
        raise SystemExit("release checks failed; refusing to build")


def build(version: str, files: list[str], out_dir: Path) -> tuple[Path, str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{PREFIX}-{version}.zip"
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for rel_path in files:
            source = ROOT / rel_path
            data = source.read_bytes()
            info = zipfile.ZipInfo(f"{PREFIX}/{rel_path}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 & 0xFFFF) << 16
            archive.writestr(info, data)
    digest = hashlib.sha256(out.read_bytes()).hexdigest()
    (out_dir / f"{out.name}.sha256").write_bytes(
        f"{digest}  {out.name}\n".encode("utf-8")
    )
    return out, digest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(DIST), help="output directory (default: dist)")
    parser.add_argument(
        "--allow-dirty",
        action="store_true",
        help="build from an uncommitted worktree (local dry run only)",
    )
    parser.add_argument(
        "--skip-check",
        action="store_true",
        help="skip check_release.py (not for a real release)",
    )
    parser.add_argument(
        "--worktree",
        action="store_true",
        help="walk the worktree instead of using git ls-files",
    )
    args = parser.parse_args()

    if not args.skip_check:
        run_release_check()

    check_clean(args.allow_dirty)
    version = read_version()

    if args.worktree or git_output("rev-parse", "--is-inside-work-tree") is None:
        files = walk_files()
        source = "worktree"
    else:
        files = git_files(include_untracked=args.allow_dirty)
        if files is None:
            files = walk_files()
            source = "worktree"
        else:
            source = "git"

    if not files:
        raise SystemExit("no files to package")

    out, digest = build(version, files, Path(args.output_dir))
    size = out.stat().st_size
    print(f"version: {version}")
    print(f"source:  {source}")
    print(f"files:   {len(files)}")
    print(f"zip:     {out}")
    print(f"size:    {size} bytes")
    print(f"sha256:  {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
