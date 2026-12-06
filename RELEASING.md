# Releasing

This repository is a skill, not a package on a registry. A release is a tagged commit plus a reproducible zip and its sha256.

## One-time setup

```bash
git remote add origin <your-repository-url>
git push -u origin main
```

No remote is configured in the working copy used to prepare the public preview. Replace `<your-repository-url>` with the real URL before publishing; do not put a guessed URL into `README.md`.

## Version bump

Update all of these together:

1. `SKILL.md` frontmatter `version`
2. `SKILL.md` title (`# PPT Director（PPT 总导演 vX.Y.Z）`)
3. `SKILL.md` bottom version history
4. `CHANGELOG.md` first `## x.y.z`
5. Status line in `README.md`
6. Status line in `README.en.md`

The release check fails if `SKILL.md` and `CHANGELOG.md` disagree.

## Pre-flight

```bash
python scripts/check_release.py
```

Expected: `PASS`, with the template lint reporting 0 errors and 0 warnings. The check is offline and uses only the Python standard library.

Also review:

- `git status --short` is clean;
- no real deck, client asset, screenshot, or credential is staged;
- `README.md` and `README.en.md` have the same sections in the same order;
- any new engine command has a tested version or is marked **未验证**.

## Build

```bash
python scripts/build_release.py
```

Output:

```text
dist/ppt-director-<version>.zip
dist/ppt-director-<version>.zip.sha256
```

The zip has a top-level `ppt-director/` directory. The build refuses a dirty working tree by default; use `--allow-dirty` only for a local dry run.

The archive is deterministic: file order comes from `git ls-files`, and zip timestamps are fixed. Rebuilding the same commit should produce the same sha256.

## Verify the artifact

Do not trust a successful build. Unpack the zip and rerun the lint from the unpacked copy.

Linux / macOS:

```bash
rm -rf /tmp/ppt-director-release
unzip -q "dist/ppt-director-<version>.zip" -d /tmp/ppt-director-release
cd /tmp/ppt-director-release/ppt-director
python scripts/deck_lint.py templates/deck.json \
  --facts templates/fact-ledger.md \
  --storyboard templates/storyboard.md
```

Windows PowerShell:

```powershell
Remove-Item -Recurse -Force "$env:TEMP\ppt-director-release" -ErrorAction SilentlyContinue
Expand-Archive "dist\ppt-director-<version>.zip" -DestinationPath "$env:TEMP\ppt-director-release"
Set-Location "$env:TEMP\ppt-director-release\ppt-director"
python scripts\deck_lint.py templates\deck.json `
  --facts templates\fact-ledger.md `
  --storyboard templates\storyboard.md
```

The unpacked copy must print `result: PASS` with 0 errors and 0 warnings.

## Tag and publish

```bash
git tag -a "v<version>" -m "ppt-director <version>"
git push origin "v<version>"
```

Create a GitHub Release from the tag and attach:

- `dist/ppt-director-<version>.zip`
- `dist/ppt-director-<version>.zip.sha256`

Paste the sha256 into the release notes so users can verify the download.

## After publishing

- Check the repository's Security tab; enable private vulnerability reporting if available.
- Confirm the issue templates and CI workflow are active.
- Do not rewrite a published tag. Bump the patch version instead.
- If the release contains a mistake, publish a new patch and say what changed.
