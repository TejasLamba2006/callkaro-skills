# Voice agent settings playbook

What each newer voice-agent setting does, its field and default, and how to set it for a better bot.
Field names verified against a live version read with `cku agents get --versions`. Workflow
versions/A/B/trigger window: `callkaro-workflows`. Widget: `callkaro-widget-integrations`. Campaign
limits and exports: `callkaro-calls-api`. Every feature in one list: `callkaro-features`.

Values marked **(suggested)** are starting points reasoned from how the setting works, not measured on calls. Simulate before relying on them, and replace them with measured values when you have them. Unmarked defaults and ranges come from the docs, the CLI validator or the dashboard.

Rules that apply to all of this: work on a cloned version, never a live one; change only the
field asked for; whole-object fields are read, modified and sent back complete.

## Settings (version level unless marked)

### Advanced silence strategy

| Field | Values / default | Use |
|---|---|---|
| `silence_strategy` | `basic` (default) \| `advanced` | `advanced` turns on per-message settings from `silence_steps`. |
| `silence_steps` | object[], default `[]` | Entry *i* configures silence message *i+1*. Only the first `silence_count` entries are used. |
| `silence_count` | int, default 2 | Messages before the call ends (~1 s after the last one). Still applies with `advanced`. |

Each `silence_steps` entry:

| Key | Values | Meaning |
|---|---|---|
| `wait` | seconds, >= 0; falls back to `silence_wait` | Caller silence before this message. |
| `mode` | `default` \| `custom` \| `dynamic` \| `ignore` | `default` built-in check-in line; `custom` your exact `message` (required, `{{vars}}` allowed); `dynamic` the model writes one from `instructions`; `ignore` the model re-asks its last question instead of asking "are you there". |
| `message` | string | Required when `mode` is `custom` and the step is spoken. |
| `instructions` | string | Only for `dynamic` / `ignore`. Empty uses the platform default. |
| `language` | `en hi kn ta te mr gu bn ml multi`; falls back to `silence_language` | Only for `default` mode. |
| `allow_interruptions` | bool, default `true` | Whether the caller can talk over this message. |

Any caller speech restarts the ladder from step 1. Switching back to `basic` keeps the steps saved
but unused. The array replaces the saved one: send it whole.

**(suggested)** Escalating ladder for outbound Hinglish:

```json
{
  "silence_strategy": "advanced",
  "silence_count": 3,
  "silence_steps": [
    { "wait": 4, "mode": "ignore", "instructions": "Gently repeat your last question in one short line, in the caller's current language.", "allow_interruptions": true },
    { "wait": 6, "mode": "custom", "message": "{{customer_name}} ji, kya aap line par hain?", "allow_interruptions": true },
    { "wait": 6, "mode": "custom", "message": "Lagta hai abhi baat nahi ho pa rahi, main aapko thodi der mein call karta hoon. Dhanyavaad.", "allow_interruptions": false }
  ]
}
```

- Step 1 `ignore` beats "are you there?" when the caller is likely thinking (price, date, document
  questions). Step 2 confirms presence. The last step is a closing line with interruptions off.
- If the last step is the call's closing line, it must also be in `end_call_msg` or the bot just
  waits for the time-out.
- Default stays `basic` (house recommendation). Use `advanced` only when different messages per
  step are wanted. `custom` messages are fixed text: write one per language the version speaks or
  use `dynamic` on multilingual versions.
- The transcriber switch to `secondary_transcriber` on the 2nd silence message still applies; keep
  `silence_count` >= 2.
- The CLI validator rejects: bad `mode`/`language`, negative `wait`, non-boolean
  `allow_interruptions`, and a spoken `custom` step with no `message`.

### Gender detection audio length

| Field | Default | Meaning |
|---|---|---|
| `detect_gender` | `false` | On: detect caller gender from audio and inject `gender_prompt_snippet` (`{gender}` = male/female). |
| `gender_detection_strategy` | `default` | `default` pitch estimate; `advanced` dedicated speech model, more accurate. |
| `gender_detection_delay` | 30 s | Caller audio ignored for this long after they first speak (skips IVR/voicemail greetings). |
| `gender_detection_min_audio` | 2 s, minimum 0.1 | Caller speech analysed after the delay before deciding. |

A call that ends before `delay + min_audio` of caller speech never gets a gender. For outbound
qualification calls (short answers, 1-3 minutes) the default 30 s delay means most calls never
detect. **(suggested)** If sir/ma'am matters: `gender_detection_delay` 3-8, `gender_detection_min_audio` 1-1.5,
`gender_detection_strategy: "advanced"`. Until detection fires the prompt must use a neutral form
("aap", "ji"), never guess. Keep `detect_gender` off when the script does not change with gender.

### Start agent after recording is live (browser tests only)

Builder test panel switch **Start agent after recording starts**, on by default. The agent stays
silent until recording is live (max 10 s, then starts anyway). Only browser test calls, not phone
calls. Leave it on when reviewing openings so the first line is in the recording.

### Platform default config

New agents start from a standard config per prompt mode and language set by the CallKaro team in
Monitor (voice, transcriber, models). Account-owned settings (numbers, functions, KBs, webhook) are
never copied, and settings the account cannot use are skipped. Consequence: after
`cku agents create`, read the version back before assuming any value; do not rely on old defaults
you remember.

### LLM failover (automatic)

If the agent's model is marked down when a call starts:
1. healthy `secondary_model` takes over for that call;
2. else a healthy model from another family (`arjuna` to GPT; GPT/Gemini to `callkaro/arjuna-2.5`);
3. else the configured model is kept.

Saved settings never change. **Bedrock, realtime and fine-tuned models are not covered**, so those
must have a `secondary_model`. Always set `secondary_model` from a different provider than `model`
anyway: it is the only failover you control, and the automatic one may land on a model your prompt
was never tested on. Simulate the version on the secondary model at least once.

### Assamese voices

Sarvam provider, model `bulbul:v4-flash`: **Kangkana - Conversational**, **Mouchumi -
Conversational** (Assamese accent). Discover the exact ids with `cku voices --json`; never type them
from memory. Pair with a transcriber whose language list covers the caller.

### Editable knowledge bases (per-KB settings)

```json
{
  "knowledges": ["<kbId>"],
  "knowledge_base_config": {
    "per_kb": {
      "<kbId>": { "when_to_use": "Questions about fees, EMI, refunds", "query_prompt": "", "top_k": 5, "similarity_pct": 75 }
    }
  },
  "msg_while_executing_knowledge_base": ["Ek minute, main check karke batata hoon."]
}
```

- `when_to_use` is required (<= 300 chars) and is what the model reads to pick a KB. Write it as
  the caller's question types, specific enough to separate two KBs.
- `top_k` 1-20 (docs: 3-5 is ideal), `similarity_pct` 0-100 (default 75; lower returns more,
  noisier hits). `query_prompt` empty = standalone English question.
- Settings are per agent version, not per KB: another agent on the same KB keeps its own.
- `per_kb` is replaced whole. Use `cku kb attach/detach` (they merge) instead of a raw `--set`.
- Top-level `top_k` / `similarity_pct` / `query_prompt` are legacy fallbacks only.

```bash
cku kb list
cku kb create --name "Fees FAQ" --file faq.pdf            # pdf/csv/txt, 50 MB; scanned PDFs index nothing
cku kb attach <agentId> --versions <v> --kb <id> --when-to-use "..." --top-k 4 --similarity 75
cku kb detach <agentId> --versions <v> --kb <id>
```

### Outbound number strategies (agent level: `phoneNumberStrategyId`)

A saved ordered list of up to 10 owned numbers (dashboard **Phone Numbers, Rolling Strategy**). Per
call, retries included, the first number that is inside its IST working hours on an allowed day,
under its `dailyCap`, and has not called this lead in 30 days. After all numbers have called the
lead, `endOfStack`: `loop` (default), `last`, `least`.

- No number available: falls back to the agent's `outboundPhoneNumber`. Always keep one set.
- `preferred_did_number` on a call wins over the strategy. Browser tests ignore it. Batch calls:
  first attempt uses the outbound number, retries use the strategy. Non-verified accounts always
  use the default number.
- One strategy is shared by many agents: an edit hits every agent on it, live ones included.
  Check `cku outbound-strategies list` first and confirm with the user.
- A **super strategy** (one per account) covers every agent without its own strategy, and every
  new agent. Order: the agent's own strategy, else the super strategy, else `outboundPhoneNumber`.
  `cku outbound-strategies super` shows it; setting or clearing it changes live dialling for
  every uncovered agent, so confirm first.
- `dailyCap` counts every call from that number across all strategies.

```bash
cku numbers list --json
cku outbound-strategies create --name "Day rotation" --numbers <id1>,<id2>,<id3> \
  --hours 10:00-19:00 --days mon-sat --daily-cap 150 --end-of-stack loop
cku agents set-outbound-strategy <agentId> --strategy <strategyId>     # or --clear
cku outbound-strategies assign <strategyId> --add <agentId>
cku outbound-strategies super <strategyId>                            # account-wide default; --clear removes it
```

Use it for high-volume outbound (spam flags, pick-up rate on retries). **(suggested)** 2-3 numbers per strategy
with caps is a good start; numbers with a spam flag cannot be added.

### Advanced A/B with JavaScript routing (agent level)

Fields: `advancedAbTestEnabled`, `advancedAbTestMode` (`rules` | `js`), `advancedAbTestRules`,
`advancedAbTestJsCode`. Rules and code are alternatives; switching keeps the other saved.

```js
async function route(context) {
  // context.metadata, context.user_phone_number (digits, no +), context.agent_phone_number (inbound only),
  // context.versions (active version ids), context.languages (published or in standard A/B)
  const city = String(context.metadata.city || '').toLowerCase();
  if (['guwahati', 'dibrugarh'].includes(city)) return context.languages.find(l => l === 'hi');
  if (Number(context.metadata.lead_score) >= 80) return '<versionId>';
  // nothing returned: standard A/B then published version decide
}
```

- Return a version id from `context.versions`, a language from `context.languages`, or nothing.
  Anything else, a throw, or > 5 s runtime is logged and the call falls through; the call never
  fails because of the code.
- Available: `axios`, `moment`, `_`, `console`, `x_secrets['name']`. No `require`, `process`,
  `eval`, files. Put a ~3 s timeout on every API call: the caller waits while it runs.
- Validate anything from an external API against `context.versions` / `context.languages`.
- Dry run before saving, always:

```bash
cku agents ab-advanced <agentId> --test --js @route.js --metadata '{"city":"Guwahati"}'
cku agents ab-advanced <agentId> --js @route.js          # save + enable
cku agents ab-advanced <agentId> --mode rules            # back to saved rules
cku agents ab-advanced <agentId> --show --json
```

Same limits as rules: batch calls and WhatsApp resolution ignore it; inbound has only the last
call's metadata; an explicit version on the request bypasses it. Versions referenced by rules
cannot be deleted or deactivated.

### Pathway Wait node (type 3 only)

```json
{ "capability": "hold", "node_type": "wait", "is_starting": false, "system_prompt": "",
  "wait_config": { "seconds": 5, "next_capability": "sales" } }
```

- Reachable only from IVR routes (`options`, `conditions`, `no_input_next`, `invalid_key_next`),
  never from LLM transitions. Not a start node. `next_capability` is an LLM or IVR node, not
  `end_call` or another wait.
- Caller hears silence; keys pressed during the wait are dropped.
- Use it to give a pre-call lookup time to finish before the LLM node, or to space two
  announcements. To hang up after a pause: wait to an IVR node with `hangup_after_message: true`.
- **(suggested)** Keep it short (2-5 s). Silence on a phone line reads as a dropped call; if longer, play a
  `msg_while_switching` line on the next IVR node.

### Commit messages, history, compare, revert

Every create, save or import records a commit with a required message (10-500 chars; dashboard
also asks a Commit Name, >= 3 chars). Always pass `--commit "<why, not what>"` on
`cku agents update`, e.g. `--commit "Advanced silence ladder: ignore then name check then close"`.

```bash
cku agents commits <agentId> [--versions <v>]
cku agents compare <agentId> --a <vA> --b <vB> [--field post_call_variables]
cku agents compare <agentId> --commits --a <cA> --b <cB>
cku agents revert <agentId> <commitId>        # overwrites; live at once if published/in A/B
```

Dashboard **Compare Versions** has a **Post Call** tab (variables added/removed/changed). Before
any push, compare the target version with its source and read the post-call diff too.

### Run Post-Call (dry run, dashboard only)

Prompt Tune page, **Run Post-Call**: re-runs post-call analysis on an existing call's transcript
with the version's current post-call settings, 1-10 iterations, writes nothing. Hangup reason can
be changed to test reason-dependent logic. Skipped for voicemail, empty transcript, 0 duration, or
when the duration bucket is `DEFAULT_VALUES`.

**(suggested)** Use it after every post-call variable change: pick 3-5 real calls (converted, not converted, short,
callback), run 5 iterations each. A variable that changes across iterations needs a tighter
description or enum. No CLI command exists yet; ask the user to run it or use the dashboard.

### Switchable languages in old exports

Exports made before the switchable-languages save fix (Dec 2026) may lack `switchableLanguages`;
re-export an old file before using it as a template.

### AI-FDE save checks (copy them in review)

AI-FDE blocks saves with: unreachable pathway stages, a spoken placeholder (`[PLACEHOLDER]`,
`[CUSTOMER_NAME]`), code functions with no code and no API, invalid function names, two end-call
functions. The CLI does not check these: run them by hand before any `cku agents update`.
