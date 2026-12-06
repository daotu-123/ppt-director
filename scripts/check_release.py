#!/usr/bin/env python3
"""Static release checks for ppt-director.

No third-party dependencies. Run from the repository root or anywhere:

    python scripts/check_release.py

Exit code 0 means every check passed.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "SKILL.md",
    "README.md",
    "README.en.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SAFETY.md",
    "SECURITY.md",
    "THIRD_PARTY_NOTICES.md",
    "AGENTS.md",
    "RELEASING.md",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    "scripts/deck_lint.py",
    "scripts/check_release.py",
    "scripts/build_release.py",
    "scripts/export_slides.ps1",
    "scripts/check_overflow.ps1",
    "scripts/read_transitions.ps1",
    "templates/brief.md",
    "templates/fact-ledger.md",
    "templates/storyboard.md",
    "templates/deck.json",
    "templates/qa-report.md",
    "examples/README.md",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/workflows/ci.yml",
]

for i, name in enumerate(
    [
        "brief-and-facts",
        "visual-systems",
        "storyboard",
        "engine-routing",
        "motion-grammar",
        "quality-gates",
        "delivery",
        "paper-editorial",
        "production-runbook",
        "transition-grammar",
    ],
    1,
):
    REQUIRED.append(f"references/{i:02d}-{name}.md")

TEXT_SUFFIXES = {
    ".md",
    ".py",
    ".ps1",
    ".yml",
    ".yaml",
    ".json",
    ".txt",
    ".toml",
    ".ini",
    ".cfg",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
}

SKIP_DIRS = {".git", "dist", "__pycache__", ".pytest_cache", ".venv", "venv", "node_modules"}

ABSOLUTE_PATH = re.compile(r"(?<![A-Za-z0-9])(?:[A-Za-z]:[\\/]|/(?:Users|home)/)")
PERSONAL = [
    (re.compile(r"\bAdministrator\b"), "Windows account name"),
    (re.compile("\u96f7\u656c"), "author real name"),
    (re.compile("\u5357\u534e"), "school name"),
]
SECRETS = [
    (re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"), "OpenAI-style secret key"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"), "GitHub token"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"), "Slack token"),
]

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"```.*?```", re.S)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def iter_text_files():
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in {".gitignore", ".gitattributes", ".editorconfig"}:
            yield path
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            yield path


def check_required(failures: list[str]) -> None:
    missing = []
    empty = []
    for item in REQUIRED:
        if item.endswith("/"):
            matches = list(ROOT.glob(item + "*"))
            if not matches:
                missing.append(item + "*")
            elif all(p.stat().st_size == 0 for p in matches):
                empty.append(item + "*")
            continue
        path = ROOT / item
        if not path.is_file():
            missing.append(item)
        elif path.stat().st_size == 0:
            empty.append(item)
    if missing:
        failures.append("missing required files: " + ", ".join(missing))
    if empty:
        failures.append("empty required files: " + ", ".join(empty))
    if not missing and not empty:
        print(f"[ok] required files: {len(REQUIRED)} entries")


def check_versions(failures: list[str]) -> str | None:
    skill = ROOT / "SKILL.md"
    changelog = ROOT / "CHANGELOG.md"
    if not skill.is_file() or not changelog.is_file():
        return None

    skill_text = read_text(skill)
    match = re.search(r'^version:\s*["\']([^"\']+)["\']\s*$', skill_text, re.M)
    if not match:
        failures.append("SKILL.md: frontmatter version not found")
        return None
    version = match.group(1)

    cl_text = read_text(changelog)
    cl_match = re.search(r"^##\s+(\d+\.\d+\.\d+)\b", cl_text, re.M)
    if not cl_match:
        failures.append("CHANGELOG.md: no top-level semantic version")
        return version
    cl_version = cl_match.group(1)
    if version != cl_version:
        failures.append(f"version mismatch: SKILL.md={version}, CHANGELOG.md={cl_version}")

    title = f"v{version}"
    if title not in skill_text:
        failures.append(f"SKILL.md: title does not contain {title}")
    print(f"[ok] version: {version}")
    return version


def check_readmes(failures: list[str], version: str | None) -> None:
    zh = ROOT / "README.md"
    en = ROOT / "README.en.md"
    if not zh.is_file() or not en.is_file():
        return
    zh_text = read_text(zh)
    en_text = read_text(en)

    if "README.en.md" not in zh_text:
        failures.append("README.md: missing link to README.en.md")
    if "README.md" not in en_text:
        failures.append("README.en.md: missing link to README.md")
    if version:
        for name, text in (("README.md", zh_text), ("README.en.md", en_text)):
            if version not in text:
                failures.append(f"{name}: status line does not mention {version}")
    print("[ok] README language links")


def check_links(failures: list[str]) -> None:
    checked = 0
    broken = []
    for path in iter_text_files():
        if path.suffix.lower() != ".md":
            continue
        text = FENCE_RE.sub("", read_text(path))
        for target in LINK_RE.findall(text):
            target = target.strip("<>")
            if not target or target.startswith(("#", "/", "http://", "https://", "mailto:", "tel:", "data:")):
                continue
            if target.startswith("../../"):
                # GitHub UI links such as ../../issues; they do not resolve in a checkout.
                continue
            target = unquote(target.split("#", 1)[0])
            if not target:
                continue
            candidate = (path.parent / target).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                broken.append(f"{rel(path)} -> {target} (outside repository)")
                continue
            checked += 1
            if not candidate.exists():
                broken.append(f"{rel(path)} -> {target}")
    if broken:
        failures.append("broken relative links:\n  " + "\n  ".join(broken))
    else:
        print(f"[ok] relative links: {checked} checked")


def check_text(failures: list[str]) -> None:
    path_hits = []
    personal_hits = []
    secret_hits = []
    for path in iter_text_files():
        text = read_text(path)
        for lineno, line in enumerate(text.splitlines(), 1):
            if ABSOLUTE_PATH.search(line):
                path_hits.append(f"{rel(path)}:{lineno}: absolute path")
            for pattern, label in PERSONAL:
                if pattern.search(line):
                    personal_hits.append(f"{rel(path)}:{lineno}: {label}")
            for pattern, label in SECRETS:
                if pattern.search(line):
                    secret_hits.append(f"{rel(path)}:{lineno}: {label}")
    if path_hits:
        failures.append("absolute paths found:\n  " + "\n  ".join(path_hits[:20]))
    else:
        print("[ok] no absolute drive or home paths")
    if personal_hits:
        failures.append("personal identifiers found:\n  " + "\n  ".join(personal_hits[:20]))
    else:
        print("[ok] no author/school identifiers")
    if secret_hits:
        failures.append("possible secrets found:\n  " + "\n  ".join(secret_hits[:20]))
    else:
        print("[ok] no common secret patterns")


def check_template_lint(failures: list[str]) -> None:
    script = ROOT / "scripts" / "deck_lint.py"
    deck = ROOT / "templates" / "deck.json"
    facts = ROOT / "templates" / "fact-ledger.md"
    storyboard = ROOT / "templates" / "storyboard.md"
    if not all(p.is_file() for p in (script, deck, facts, storyboard)):
        return
    command = [
        sys.executable,
        str(script),
        str(deck),
        "--facts",
        str(facts),
        "--storyboard",
        str(storyboard),
    ]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    output = (result.stdout or "") + (result.stderr or "")
    if result.returncode != 0:
        failures.append("template lint failed:\n" + output.strip()[-4000:])
        return
    if "result: PASS" not in output:
        failures.append("template lint did not print 'result: PASS':\n" + output.strip()[-4000:])
        return
    if re.search(r"errors:\s*[1-9]", output):
        failures.append("template lint reported errors:\n" + output.strip()[-4000:])
        return
    print("[ok] template lint: PASS")


def main() -> int:
    failures: list[str] = []
    print(f"repository: {ROOT}")
    check_required(failures)
    version = check_versions(failures)
    check_readmes(failures, version)
    check_links(failures)
    check_text(failures)
    check_template_lint(failures)

    if failures:
        print("\nFAIL")
        for item in failures:
            print(f"- {item}")
        return 1
    print("\nPASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
