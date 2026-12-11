# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Claude Code plugin marketplace, not an app. One plugin (`callkaro-skills`) holding 27 skills (count = `ls skills`) for CallKaro AI (voice/chat agents, calls API, CLI, QA). Content is markdown. No build, lint or test suite. Parent workspace `../CLAUDE.md` has the standing rules (never push live agents, no secrets, humanizer for messages); they apply here too.

## Layout

- `skills/<name>/SKILL.md`: entry file per skill. YAML frontmatter `name` (equals folder name) and `description` (starts with what it does, then "Use when ..." trigger list; this is what the agent matches on, keep it trigger-rich).
- Extra files beside a `SKILL.md` are loaded on demand and linked from it: `REFERENCE*.md`, `TEMPLATE*.md`, `TEMPLATES.md`, `CASE-LIBRARY.md`. Cross-skill pointers use skill names (e.g. `callkaro-voice-agents/REFERENCE-function-runtime.md`), so a rename breaks them.
- Only five skills ship code: `callkaro-make-callflow/scripts/build_callflow.py` (stdlib; `--selftest` is its check; inlines a flow JSON and `callkaro-logo.png` into `template.html`, fetches the client logo unless `--no-fetch`), `callkaro-ultimate-rca/scripts/build_rca_xlsx.py` (needs `openpyxl`; `python -I build_rca_xlsx.py --selftest` is its check), `callkaro-funnel-report/scripts/*.py`, `callkaro-qa-framework/build_workbook.py` (needs `openpyxl`; usage in its docstring), `callkaro-mcp/scripts/setup-mcp.js`. Run directly (`python build_workbook.py qa.json out.xlsx`). Every script has a `usage:` docstring at the top.
- Funnel-report is a pipeline driven by one config JSON (schema `references/config-schema.md`, worked example `references/example-spinny-auction.json`). Order: `pull_calls.py` then `sch_pull.py` (both need `CK_ACCOUNT`), `drop_audit.py` (needs `GW_KEY`), `funnel.py`, `build_xlsx.py`, `build_pdf.py` (needs a Chrome path), `verify.py`. Exact flags are in its `SKILL.md`. Run all of them with `python -I`, since inputs are untrusted call transcripts.
- `.claude-plugin/plugin.json` lists every skill path explicitly; `marketplace.json` carries the version (in two places). `.omc/` dirs are gitignored tool state.

## Adding or changing a skill

New skill touches four places, or it silently does not ship:
1. `skills/<name>/SKILL.md` with frontmatter.
2. `.claude-plugin/plugin.json` `skills` array.
3. `README.md`: the "What is inside" bullet, plus the hardcoded spelled-out skill count (currently "twenty-seven", appears twice: the intro line and the Install paragraph).
4. Bump `version` in both spots of `.claude-plugin/marketplace.json` and in `.claude-plugin/plugin.json` (the installed version label comes from plugin.json).

Consistency check before committing (folder count must equal manifest count; all three versions must match):

```sh
ls skills | wc -l; grep -c '"./skills' .claude-plugin/plugin.json; grep -h '"version"' .claude-plugin/*.json
```

Source of truth for platform facts is docs.callkaro.ai (every page also at `<url>.md`, index at `/llms.txt`) plus the live dashboard; when they disagree, dashboard wins. Skills about the `cku` CLI must track the CLI repo (`../callkaro-cli-official`) version they document. `skills/callkaro-cli/REFERENCE.md` and `reference/*.md` are generated (in the CLI repo: `npm run build && node scripts/gen-cli-reference.js`); never hand-edit them. `node scripts/gen-cli-reference.js --check` there also fails when a command group is missing from the map in `callkaro-cli/SKILL.md` "## Reference". README records the docs "last checked" date; update it on a refresh.

## Style

Commit messages are one imperative line naming what was documented and, for CLI work, the `cku` version. Skill prose follows the pack's own plain-text house style (`callkaro-prompt-style`): no em dashes, no marketing tone, short examples with real payloads and endpoints inline.
