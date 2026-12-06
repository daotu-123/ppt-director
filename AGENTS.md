# Agent notes

This file is for coding agents and maintainers working **on this repository**, not for the skill's runtime users.

## Scope

- This is a **director-only** skill. Do not add a slide renderer, a layout engine, or a full PPTX generator.
- Route production to the engines listed in `references/04-engine-routing.md`.
- Write only the difference from an engine's own documentation. Link to the engine instead of copying its workflow.
- Keep the skill usable without any author-specific path, deck, screenshot, or credential.

## Before finishing a change

```bash
python scripts/check_release.py
```

It must print `PASS`. The check validates:

- required files;
- `SKILL.md` version vs `CHANGELOG.md` top version;
- Chinese/English README cross-links;
- relative Markdown links;
- no absolute drive paths or personal identifiers;
- no common secret patterns;
- the bundled template still passes `deck_lint.py`.

If you changed a command that needs PowerPoint or a third-party engine, state the version you tested and mark anything unrun as **未验证**.

## Versioning

Version lives in two places and must match:

1. `SKILL.md` frontmatter `version`
2. `CHANGELOG.md` first `## x.y.z`

Also update the status line in `README.md` and `README.en.md`, the title in `SKILL.md`, and the version history at the bottom of `SKILL.md`.

Use `0.x.y` for the public preview. Do not call it `1.0.0` until at least three different real scenarios have passed the full workflow.

## Privacy gate

Never commit:

- real client decks, logos, screenshots, internal metrics, or product claims;
- a contributor's absolute paths, usernames, school, or account handles;
- API keys, tokens, cookies, or `.env` files;
- generated `.pptx`, `.pdf`, or rendered PNGs from a client project.

Use synthetic content. The bundled template is intentionally generic.

## Documentation style

- Chinese is the primary language; `README.en.md` is a full English counterpart.
- Keep section order aligned between the two READMEs.
- Short rules, explicit failure modes, no marketing language.
- Prefer a table or a command over a paragraph.

## Release

See `RELEASING.md`. A release is not done until the zip has been unpacked and `deck_lint.py` has been rerun from the unpacked copy.
