# ppt-director

**A director-only skill for [Hermes Agent](https://github.com/NousResearch/hermes-agent).**
It decides what a deck says, which visual system it uses, which engine produces it, and whether it is ready to ship. It does **not** render slides itself.

[中文](README.md) | English

> **0.2.3 public preview.** This is a developer preview. The workflow, file layout, and gate definitions may change between minor versions. Pin a tag or commit if you need a stable install. Read [SAFETY.md](SAFETY.md) before running the local scripts.

---

## What it is

A control layer for a complete deck. It does four things:

1. **Decide the content**: one claim per slide; every hard number has a source.
2. **Choose the visual system**: pick one of E01–E10 plus V11 paper-editorial, and approve it with real sample slides first.
3. **Route the engine**: editable PPTX, HTML, single-file HTML, or image-based deck goes to the appropriate production engine.
4. **Accept and deliver**: ten hard gates; no gate, no delivery.

It does not reimplement any PPT engine. Production is delegated to `ppt-master`, `html-ppt`, `guizang-ppt-skill`, `dashi-ppt`, `huashu-design`, `codex-ppt`, `ppt-effect-studio`, and similar tools. This skill is the decision layer and the acceptance layer.

## What it is not

- Not a slide generator; it does not replace `python-pptx` or a layout engine.
- Not ten interchangeable animation templates; E01–E10 are ten **visual skins + transition signatures**, not ten effects to mix freely.
- Not one-click output; G0/G1/G2 require user confirmation, and G3 requires a full-resolution page-by-page review.
- Not cross-platform verified; the current validation is on Windows 10/11 with PowerPoint COM.

## Status and compatibility

**0.2.3 public preview.** One real 13-page product deck has been taken through the full workflow: 314 entrance animations, `fade` / `push` / `reveal` transitions, and `deck_lint.py` PASS with 0 errors and 0 warnings. The real sample deck is not distributed; see “Known limitations”.

Compatibility notes:

- The skill is a **developer preview**. Breaking changes are possible before 1.0.0.
- The workflow and reference files are platform-neutral, but the COM helper scripts are Windows + PowerPoint only.
- Third-party engine commands and parameters change independently; this repository does not pin engine versions.
- The Chinese and English READMEs are maintained as a pair. If they disagree, the Chinese version is the source of truth for this preview.

## Install

Put the whole directory into the Hermes skills directory, keeping the directory name `ppt-director`:

```bash
# Use the skills root of your Hermes installation
cp -r ppt-director "$HERMES_SKILLS_HOME/ppt-director"
```

Common locations:

- Windows: `%USERPROFILE%\.hermes\skills\ppt-director`
- macOS / Linux: `~/.hermes/skills/ppt-director`

Then load it in a session:

```text
skill_view(name='ppt-director')
```

## Dependencies

**Required**

- Python 3.10+
- A production engine. The default recommendation is `ppt-master` for editable `.pptx`.
- `scripts/deck_lint.py` uses only the Python standard library.

**Optional**

| Need | Engine / skill |
|---|---|
| Editable PPTX, defense, review | `ppt-master` |
| Web presentation, presenter mode, 36 themes | `html-ppt` |
| Single-file HTML, magazine or Swiss style | `guizang-ppt-skill` |
| Fast variants, browser editing | `dashi-ppt` |
| Brand-level direction exploration | `huashu-design` |
| Full-page image PPTX | `codex-ppt` |
| Ten effect masters, entrance motion injection | `ppt-effect-studio` |
| Paper, lab meeting, literature review | `nature-paper2ppt` |
| Screenshot or scanned PDF restoration | `nature-image2ppt` |
| Scripted PPTX read/write | `powerpoint` |
| Infographic or diagram assets | `baoyu-infographic` / `diagram-design` |

These engines have their own licenses and dependencies. This repository does not bundle them. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Path variables

This skill does not hard-code the author's local paths. External engines and data directories are configured with environment variables:

| Variable | Points to | When needed |
|---|---|---|
| `PPT_DIRECTOR_HOME` | This skill's root | Running `deck_lint.py`, resolving references |
| `PPT_MASTER_HOME` | `ppt-master` repository root (contains `.venv` and `skills/ppt-master`) | Editable PPTX route |
| `PPT_EFFECT_HOME` | `ppt-effect-studio` | Effect library, motion injection, structure checks |
| `DECK_DIR` | Your deck working directory | All outputs and intermediates |

Other optional variables: `HTML_PPT_HOME`, `GUIZANG_HOME`, `DASHI_HOME`, `HUASHU_HOME`, `CODEX_PPT_HOME`, `NATURE_PAPER2PPT_HOME`, `NATURE_IMAGE2PPT_HOME`, `POWERPOINT_HOME`, `BAOYU_INFOGRAPHIC_HOME`, `DIAGRAM_DESIGN_HOME`, `HALLMARK_HOME`, `BETTER_TYPOGRAPHY_HOME`, `BETTER_MOTION_HOME`.

Example (rewrite for your shell):

```bash
export PPT_DIRECTOR_HOME="/path/to/ppt-director"
export PPT_MASTER_HOME="/path/to/ppt-master"
export PPT_EFFECT_HOME="/path/to/ppt-effect-studio"
export DECK_DIR="/path/to/decks"
```

## Quick start

1. Copy the templates into a working directory:

```bash
mkdir -p "$DECK_DIR/my-deck"
cp templates/brief.md templates/fact-ledger.md templates/storyboard.md templates/deck.json "$DECK_DIR/my-deck/"
```

2. Fill in `brief.md`, then write `storyboard.md` and `fact-ledger.md`. Do not start making slides without both.

3. Run the structural check first (the template is self-contained):

```bash
python scripts/deck_lint.py templates/deck.json \
  --facts templates/fact-ledger.md \
  --storyboard templates/storyboard.md
```

Use `python` on Windows and `python3` on macOS / Linux.

4. Route to an engine using `references/04-engine-routing.md`. Produce two 1600×900 sample pages, get approval, then batch-produce the rest.

5. Before delivery, run the ten hard gates in `references/06-quality-gates.md` and write `qa-report.md`.

## The ten gates

| # | Gate | One-line check |
|---|---|---|
| Q1 | Facts | Every number has an F-id, command, definition, and same-day timestamp |
| Q2 | Single claim | The title can stand alone; one conclusion per slide |
| Q3 | Visual anchor | Every slide has a screenshot, diagram, KPI, or real image; no text-only boxes |
| Q4 | Hierarchy | Title > claim > body > note; at most three levels |
| Q5 | No overflow | Review every page at 1600×900; COM check excludes `!!` decoration |
| Q6 | Contrast | Body text ≥4.5:1; use `ACCENT_DARK` on dark backgrounds |
| Q7 | Rhythm | Adjacent pages do not repeat the same layout; at least two page types |
| Q8 | Motion | Per-slide waves, duration, and effect count stay in budget; one rhythm per deck |
| Q9 | Editability | If you promise PPTX, text boxes must be editable; image decks must be labeled |
| Q10 | Delivery | Opens, page count correct, font fallback readable, script and source files included |

See `references/06-quality-gates.md` for the detailed checks.

## Repository layout

```text
ppt-director/
  SKILL.md
  README.md
  README.en.md
  LICENSE
  CHANGELOG.md
  CONTRIBUTING.md
  SAFETY.md
  SECURITY.md
  THIRD_PARTY_NOTICES.md
  AGENTS.md
  RELEASING.md
  .editorconfig
  .github/
    ISSUE_TEMPLATE/
    pull_request_template.md
    workflows/ci.yml
  references/
    01-brief-and-facts.md
    02-visual-systems.md
    03-storyboard.md
    04-engine-routing.md
    05-motion-grammar.md
    06-quality-gates.md
    07-delivery.md
    08-paper-editorial.md
    09-production-runbook.md
    10-transition-grammar.md
  templates/
    brief.md
    fact-ledger.md
    storyboard.md
    deck.json
    qa-report.md
  scripts/
    deck_lint.py
    check_release.py
    build_release.py
    export_slides.ps1
    check_overflow.ps1
    read_transitions.ps1
  examples/
    README.md
```

Data and outputs default to:

- Effect masters: `$PPT_EFFECT_HOME/library/effects/效果1..10`
- Effect samples: `$PPT_EFFECT_HOME/exports/v10b/sheets`
- Deck outputs: `$DECK_DIR/<deck-name>/`

**Keep outputs in the project directory.** Do not write to system directories; ask first if a user home or system path is required.

## Design principles

- **Decide the message before the look.** No storyboard + fact ledger, no slides.
- **Write only the difference.** Do not copy an engine's existing workflow, commands, or layouts; duplication forks the source of truth.
- **Keep paths portable.** Relative paths inside the skill; environment variables for external engines; no author machine paths.
- **Mark what is unverified.** If you did not run it, write “未验证”; do not present a description as a result.
- **Do not touch the engine internals.** Do not rewrite engine SVG/XML; use `python-pptx` only for precise layout or readback that the engine does not cover.
- **One claim per slide.** If a slide pushes two conclusions, split it.

## Known limitations

- **Only one real pilot.** The full chain has been exercised on a 13-page product deck; more scenarios still need validation.
- **The real sample is not distributed.** The pilot deck contains third-party product claims and brand assets, so it is not suitable as an open-source sample. `templates/deck.json` is a self-contained structural example.
- **E01–E10 preview images are not bundled.** They are generated from the `ppt-effect-studio` effect library. Without that library, choose from the text cards in `references/02-visual-systems.md`.
- **Limited platform validation.** Windows 10/11 + PowerPoint COM is tested; macOS / Linux is untested. The HTML route is more portable.
- **Engine versions move.** Commands and parameters follow your installed engine; this repository does not lock third-party versions.

## Safety

The helper scripts can start PowerPoint, open a deck, and change the state of a running `POWERPNT.EXE` process. They are read-only with respect to the deck, but a malicious or damaged deck can still trigger macros or external links depending on your PowerPoint settings. Read [SAFETY.md](SAFETY.md) before running them on untrusted files; the vulnerability reporting process is in [SECURITY.md](SECURITY.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Before opening a pull request, run:

```bash
python scripts/check_release.py
```

## License

MIT. See [LICENSE](LICENSE).
