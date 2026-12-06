# Security policy

## Supported versions

This is a developer preview. Security fixes are applied to the latest `0.2.x` tag; older tags are not maintained. Pin a tag if you need a stable install, and check the changelog before upgrading.

## Reporting a vulnerability

Do **not** open a public issue with exploit details, a client deck, or credentials.

Use the repository's **Security** tab → **Advisories** → **Report a vulnerability** (GitHub private vulnerability reporting). If that is not enabled, open a minimal public issue that says only “I need a private security channel” and wait for a maintainer to respond.

Please include:

- the affected version or commit;
- the operating system and Python version;
- the PowerPoint version if a COM script is involved;
- the command or file that triggers the issue;
- the impact and a minimal reproduction, with client data removed.

## Scope

In scope:

- the scripts in `scripts/`;
- path handling and release packaging;
- documentation that could cause a user to run a destructive or unsafe command.

Out of scope:

- vulnerabilities in PowerPoint, Python, or a third-party PPT engine — report those upstream;
- a deck's own macros, external links, or embedded objects — see [SAFETY.md](SAFETY.md);
- social engineering or physical access.

## What to expect

This is a best-effort, maintainer-run project. There is no bug bounty. We will acknowledge a valid report, confirm the affected versions, and publish a fix and advisory when practical. Please give us time to release a patch before public disclosure.
