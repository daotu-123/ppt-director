# Contributing

Thanks for considering a contribution. This repository is a **director-only** skill: it routes work to production engines instead of reimplementing them.

## Good contributions

- A new routing signal: "when the user asks for X, use engine Y, because Z."
- A new gate or a sharper failure mode with a reproducible check.
- A correction to an engine command, parameter, or compatibility note.
- A generic template or a synthetic example that contains no client data.
- Documentation fixes that make the workflow easier to follow.

## Please avoid

- Copying an engine's full workflow into this repository. Link to it and write only the difference.
- Adding generated decks, brand assets, client screenshots, or third-party benchmark claims.
- Hard-coding a contributor's local absolute paths. Use the environment variables documented in `README.md`.
- Mixing several motion rhythms in one deck example.

## Before opening a PR

1. Run the release checks plus the bundled template lint:

```bash
python scripts/check_release.py
```

It should print `PASS`; the template lint inside it should report 0 errors and 0 warnings.

2. If you changed a command in a reference, say which engine version you tested it against. If you did not run it, mark it **未验证**.
3. If you add an example, use synthetic content only. Do not include a real client's logo, product screenshot, internal metric, or personal path.
4. Keep the Chinese documentation style: short rules, explicit failure modes, no marketing language.
5. Read [SAFETY.md](SAFETY.md) before adding or changing a script that opens PowerPoint or touches a deck.

## Reporting a problem

Please include:

- the command you ran;
- the engine and version;
- the expected result;
- the actual output or error text;
- whether the issue reproduces on a clean checkout.

Do not paste credentials, tokens, customer names, or private deck content into an issue.
