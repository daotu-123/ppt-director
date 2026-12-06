# Examples

This repository does **not** bundle a finished `.pptx`. The pilot deck used to validate the workflow contains third-party product claims and brand assets, so it is not appropriate as an open-source sample.

Use the self-contained template instead:

```bash
python scripts/deck_lint.py templates/deck.json \
  --facts templates/fact-ledger.md \
  --storyboard templates/storyboard.md
```

It is a 10-page synthetic deck skeleton: cover, TOC, context, thesis, architecture, modules, flow, evidence, risk, and closing. Replace the claims and fact values with your own, then route to a production engine.

If you add an example later:

- use synthetic or properly licensed content;
- remove logos, client names, personal paths, and private metrics;
- keep `brief.md`, `storyboard.md`, `fact-ledger.md`, `deck.json`, and `qa-report.md` together;
- do not commit the generated `.pptx` or rendered PNGs (they are ignored by `.gitignore`).
