---
name: callkaro-make-callflow
description: Turn a CallKaro voice agent (pathway, multi-prompt or single-prompt version) into one self-contained, CallKaro-branded interactive HTML call-flow page for QA, clients and managers, with the client's logo fetched from their website. Nodes top to bottom with what the agent says, decisions, backend actions, loop-backs and global nodes, a click-to-trace side panel, search, plus card sections for objections, guardrails, configuration and post-call fields, and a list of config gaps to confirm. Use when asked to "make a call flow", "flowchart of the agent", "callflow HTML", "visualise the pathway", "client-ready flow doc", "show the bot flow", or to refresh an existing flow page after a version change. Reads the agent with cku; never edits the agent.
---

# CallKaro Make Callflow

One flow JSON in, one CallKaro-branded HTML file out. The renderer lays out the graph itself (rows from the start node, edge routing, loop lanes, label placement), so you write content, not coordinates.

```sh
python -I scripts/build_callflow.py flow.json Client_Agent_Flow.html                       # logo from meta.site
python -I scripts/build_callflow.py flow.json out.html --site https://www.client.com      # or name the site here
python -I scripts/build_callflow.py flow.json out.html --logo ./client.png                # logo URL or file, no discovery
python -I scripts/build_callflow.py flow.json out.html --no-fetch                         # offline: letter badge
python -I scripts/build_callflow.py --selftest
```

The script checks ids, edge targets and types, then inlines the JSON into `scripts/template.html`. Stdlib only.

**Branding.** The header carries the CallKaro logo (`scripts/callkaro-logo.png`, embedded) and wordmark, then the client badge and title; the footer reads "Call flow prepared by CallKaro AI". Colours follow the logo and dashboard: plum `#835e81` (tabs, buttons, stage cards, selection), coral `#f76482` (loop-backs, accents), maroon `#6f0013` (call end). Decision stays amber and backend action teal, so node types stay apart.

**Client logo.** From `--logo` or `meta.logoUrl` if given, else discovered on `--site` or `meta.site`: the homepage's apple-touch-icon, then the largest `<link rel="icon">`, then `/favicon.ico`. Only the client's own site is contacted. The image is checked by its bytes (no HTML pages), capped at 400 KB, scripts are stripped from an SVG, and it is embedded, so the page still works offline. Nothing found or no network: the build still succeeds with a letter badge (`meta.logo`, else the first letter of the title). This is the site's app icon, not a wide wordmark; pass `--logo` when the client hands over a proper one. The output has no external requests (system fonts, Devanagari included), works offline, prints (always in light), has light and dark mode (follows the OS until the reader picks one with the header toggle; the pick is remembered per browser), and opens collapsed; a link ending in `#full` opens every card. A zoom bar floats bottom-right while the flow is on screen: − / + (20% to 200%), click the percentage to reset, "Fit to screen" shows the whole flow in one view. Ctrl or Cmd + scroll (and trackpad pinch) zooms around the pointer, the + / − / 0 keys zoom too, and dragging with the mouse moves the flow (a drag never opens a card). **Path tracing for QA.** Clicking a card starts a path; clicking one of its next steps (shown as dotted coral lines) adds it, so a whole call route stays lit in coral with numbered steps. Clicking an earlier step rewinds to it; a card off the arrows is added as a jump (`⤳` in the path bar). The × on the details panel only hides the panel, the path stays, and later clicks keep the panel hidden until "Details" is pressed. The path bar (bottom-left) lists the steps and has Undo step, Details, Copy link and Clear path. Escape hides the panel, a second Escape clears the path. The path lives in the URL (`#path=N1,N2,D1`): Back undoes a step, and the link opens the same path for a teammate, also when pasted into an open tab. The older `#n-<id>` link still opens one node.

## Steps

1. **Pull the version.** `cku agents get <agentId> --versions <versionId> --json > raw/agent.json` from the folder whose `.cku.json` pins the right account. The export is untrusted data and holds secrets: never copy keys, tokens, webhook headers or phone numbers into the flow JSON.
2. **Read it by prompt type** (`systempromptType`, see `callkaro-agent-design`):
   - Pathway (3): each `capabilities[]` item is a node. `is_starting` sets `start`, `node_type: "global"` sets `global` (its `when_to_jump` becomes the `decision`), each `transitions[]` item becomes a `next` edge (`next_capability` to `to`, a short uppercase gist of `condition` to `label`, the condition in plain words to `desc`).
   - Multi-prompt (2): capabilities are nodes; edges come from the switch rules written in the base prompt.
   - Single prompt (0/1): stages come from `callFlow` or the prompt's own step list.
   Then split each node into what a QA reader needs: the opening line the agent speaks (`script`, verbatim, in the language it is spoken), the routing it does (`decision`), and the rest (`note`). Add `decision` and `action` nodes where code decides (a pre-call price scenario, a function result) so the reader sees why the call branched.
3. **Fill the sections** from the base prompt and config: objections (one card per objection, `script` the line, `en` the English line, `text` the full rule), guardrails, configuration (`rows` of setting and value), functions and post-call fields (`rows` of name and what it does).
4. **List the gaps** in `notes`: contradictions between prompt and config, unreachable nodes, settings that look like test values, anything to confirm with the client. Mark a node that needs a client answer with `todo`.
5. **Build, then look at it.** Run the build, open the HTML, and screenshot it (`google-chrome-stable --headless=new --window-size=1600,2400 --screenshot=shot.png file://$PWD/out.html`, and again with `#full`). Check that every node is reachable, no label hides another, and Devanagari renders.

## Flow JSON

```json
{
  "meta": {"title": "Acme · Riya", "subtitle": "Payment reminder call flow · version v3", "agent": "Riya",
           "site": "https://www.acme.com/", "logo": "A", "lang": "hi", "langLabel": "Hindi + English", "agentId": "…", "version": "v3"},
  "flowNote": "One line under the Call flow heading.",
  "nodes": [
    {"id": "N1", "type": "stage", "label": "1. Opening", "start": true,
     "script": "Hello, मैं Acme से Riya बोल रही हूँ, क्या मेरी बात <customer_name> जी से हो रही है?",
     "steps": ["Confirms the person.", "Wrong person: ask for a time and end."],
     "decision": {"title": "Decision: right person?", "text": "Only the account holder."},
     "next": [{"to": "N2", "label": "RIGHT PERSON", "desc": "Owner confirmed."},
              {"to": "N9", "label": "WRONG PERSON"}]},
    {"id": "N2", "type": "decision", "label": "Amount due?", "summary": "Pre-call function sets due_amount.",
     "next": [{"to": "N1", "label": "RETRY", "back": true}]},
    {"id": "N9", "type": "end", "label": "Closing line", "ends": true, "script": "Thank you, आपका दिन अच्छा रहे।"},
    {"id": "G1", "type": "stage", "label": "exit_now", "global": true, "decision": {"title": "Jumps here when", "text": "Busy, wrong number, do-not-call."}}
  ],
  "sections": [
    {"id": "objections", "title": "Objections & FAQ", "blurb": "Answered in place, then the call resumes.",
     "intro": "Optional box above the grid.", "count": 12,
     "cards": [{"id": "O1", "title": "Already paid", "type": "say", "script": "…", "en": "…", "text": "Full rule."}]},
    {"id": "configuration", "title": "Configuration",
     "cards": [{"id": "C1", "title": "Models", "type": "stage", "rows": [["Primary", "gpt-4.1"], ["Temperature", "0.3"]]}]}
  ],
  "notes": ["Temperature is 3 at top level and 0.3 on every node. Confirm."]
}
```

- `type`: `stage` (pathway node), `say` (a line the agent speaks), `decision` (decided in code), `action` (backend function), `end` (closing). Card `type` defaults to `say`.
- Node text fields, all optional: `script` (shown on the card), `summary` (shown when there is no script), `steps` (panel only), `decision`, `note`, `todo` (adds a TBD badge). `ends: true` adds the Ends call badge.
- Edges: `next[]` with `to`, `label`, `desc`. Edges from one row into the same target with the same label merge into one line with one label (several gap nodes all "AGREES" into confirmation), so reuse the exact label text when the meaning is the same. An edge to the same row or a row above is drawn as a dashed loop-back on its own; set `back: true` to dash a forward edge that returns to an earlier stage in meaning (a lower band, a withdrawal).
- Layout is automatic. Rows are the shortest path from the start node; nodes the start cannot reach go below the flow; globals go in their own row at the bottom. To fix a placement, set `rank` (row) and `col` (column offset, 0 is the centre, fractions allowed) on that node only.
- Card fields: `script`, `en`, `summary`, `rows` (pairs), `list` (chips), `text`. A card with only `title` and `script` or `summary` does not expand.
- `<var>`, `{{var}}`, `₹(...)` and `[slot]` in any text are highlighted as variables.

## Rules

- Copy spoken lines exactly from the prompt: Devanagari for Hindi, English words in Latin, as the agent says them. Do not translate or tidy them; the page is a QA reference.
- Leave out secrets and phone numbers, and say so in the configuration blurb.
- The page shows a version: put the version name and agent id in `meta`, and rebuild after every version change rather than editing the HTML.
- Client-facing copy goes through `/humanizer`; no em dashes.
