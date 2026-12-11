---
name: callkaro-features
description: Catalogue of every CallKaro platform feature with a one-line definition, when to use it, the field or cku command behind it, and the skill that covers it in depth. Use when deciding which feature solves a problem, planning or reviewing a voice or chat agent, asking "does CallKaro have X", "how do I make the bot do Y", or before building something in code or prompt that a platform setting may already do.
---

# CallKaro feature catalogue

Every builder panel, JSON field, UI default, range and dashboard help text: `callkaro-voice-agents/REFERENCE-dashboard-fields.md`.

One entry per feature: what it is, when to reach for it, where it lives, which skill has the
details. Before writing prompt text or function code for a behaviour, check here for a setting that
already does it. Docs: https://docs.callkaro.ai (index at `/llms.txt`, every page as `<url>.md`).

The "Use when" column is guidance, not a measured rule. Fields are agent-version fields unless marked **(agent)**. Commands use `cku` (`callkaro-cli`).

## Voice agent: build

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| Prompt modes | Basic (0), Advanced (1), Multi-Prompt capabilities (2), Pathway nodes (3) | 0/1 for one-stage calls; 2 for multi-stage; 3 when stages, IVR or deterministic routing matter | `systempromptType` | `callkaro-agent-design` |
| Switch Nodes Using | Default (main LLM switches) or a separate decision model, Jev or Luna, with min confidence and history window; reads each node's description | Multi-prompt/pathway switching is wrong, jumpy or slow | `decision_model`, Transfer & Language tab | `callkaro-agent-design` |
| Per-node endpointing and VAD | Each pathway node can set its own min/max endpointing delay and manual interruption duration | Longer patience on slow-answer nodes, tighter on negotiation | `capabilities[].endpointing`, `capabilities[].vad_configuration` | `callkaro-voice-agents/REFERENCE-dashboard-fields.md` |
| Node descriptions | One-line purpose per node | Required for the Advanced decision model | `capabilities[].description` | `callkaro-agent-design` |
| Prompt snippets | Reusable prompt blocks (function calling, model response, language switch, gender) | Rules that must apply on every turn | `*_snippet` | `callkaro-prompt-style` |
| Versions | Same agent, different config per language, city or test | Any change: clone, edit, test, then publish | `cku agents clone-version`, `--versions` | `callkaro-voice-agents` |
| Commit history | Every save is a commit with a required message (10-500 chars); browse, compare, revert | Record why; diff before push; undo a bad change | `cku agents commits/compare/revert`, `--commit` | `callkaro-voice-agents` |
| Compare versions | Side-by-side diff incl. Prompt, Config, Functions, Post Call tabs | Before publishing or reviewing someone's edit | `cku agents compare --a --b [--field]` | `callkaro-agent-review-debug` |
| Platform default config | New agents start from a CallKaro standard per prompt mode and language; CLI and MCP builds follow it | Read it before building, override only what differs; always read a new agent back | Monitor admin; `cku defaults --type <t> --language <l>`, MCP `get_agent_defaults` | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| Secrets | Encrypted account values referenced as `x_secrets.NAME` | Any API key, token, header in functions or webhooks | `cku secrets` | `callkaro-functions` |
| AI-FDE | Chat assistant that builds, edits, reviews and simulates agents with setup and plan cards | Client team wants a guided build; reading call logs across calls and sims | dashboard | `callkaro-agent-design` |

## Voice agent: models, voice, speech

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| Primary/secondary LLM | Main model plus your own fallback | Always set a secondary from another provider | `model`, `secondary_model`, `temperature` (x10) | `callkaro-voice-agents` |
| Automatic LLM failover | Platform moves a call off a model marked down | Nothing to set; Bedrock, realtime, fine-tuned are not covered, so they need `secondary_model` | automatic | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| Voice + secondary voice | TTS provider, model, voice and tuning | Persona gender and language must match | `voice_configuration`, `secondary_voice_configuration` | `callkaro-voice-agents` |
| Regional voices | e.g. Assamese-accent Sarvam `bulbul:v4-flash` voices | Callers in that region | `cku voices --json` | `callkaro-voice-agents` |
| Voice rotation on retry | Different voice when calling back a no-response pickup | Repeat attempts on the same lead | `agentMemory.voice_rotation_config`, `cku agents voice-rotation` | `callkaro-voice-agents` |
| Transcriber + secondary | STT provider and languages; secondary also takes over after the 2nd silence message | Always set both, different providers | `transcriber`, `secondary_transcriber` | `callkaro-voice-agents` |
| Custom pronunciations | Text to spoken-form map | Brand names, function names leaking into speech | `customPronunciations` | `callkaro-language-packs` |
| Substrings to remove | Strips tokens before TTS | Every version (model turn markers, function names) | `substrings_to_remove` | `callkaro-voice-agents` |
| Fillers | Model-generated filler while thinking | Long tool calls; usually `none` | `filler_config` | `callkaro-voice-agents` |
| TTS caching | `response` / `sentence` / none | `sentence` for varied replies, `response` for fixed lines | `caching_strategy` | `callkaro-voice-agents` |
| Pre-format variables | Format numbers (full words, nearest hundreds/thousands/lakhs, digit by digit), dates, times, Devanagari, or LLM-formatted, before the prompt | Amounts and dates spoken naturally | `preFormatVariables`, Formatting section | `callkaro-language-packs` |

## Voice agent: call behaviour

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| Call initiation | Who speaks first, dynamic or custom opener, initial delay | Every agent; outbound usually agent-first | `speakfirst`, `speakfirst_inbound`, `initial_pause_*` | `callkaro-voice-agents` |
| End call messages | Speaking a listed line ends the call | Every closing line, in every language | `end_call_msg` | `callkaro-voice-agents` |
| Silence handling (basic) | Wait, count, language, mode, instructions shared by all silence messages | Default for most bots | `silence_wait/count/mode/language/instructions` | `callkaro-voice-agents` |
| Advanced silence strategy | Each silence message has its own wait, mode, text, interruptibility | Escalating ladder: re-ask, then name check, then close | `silence_strategy: "advanced"`, `silence_steps[]` | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| Gender detection | Detects caller gender, injects a snippet | Script uses sir/ma'am or gendered verbs | `detect_gender`, `gender_detection_strategy/delay/min_audio` | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| VAD, interruption, endpointing | Turn-taking and barge-in tuning, incl. pause-on-suspected-interruption, transcript wait, word completion grace | Bot cuts in, gets cut off, stops mid-word, or lags | `vad_configuration` (system-owned, one field at a time) | `callkaro-voice-agents` |
| Non-interruptible words | Acknowledgements that never interrupt | "haan", "ok" keep cutting the bot off | `vad_configuration.non_interruptible_words` | `callkaro-voice-agents` |
| Language switching | Same version speaks another language mid-call | Caller switches language | `language_switching`, `allowed_languages`, `language_switch_min_words` | `callkaro-language-switching` |
| Switchable languages | Hands the call to another published version | Separate scripts per language | `switchableLanguages` | `callkaro-language-switching` |
| Call memory | Gives functions `x_call_history` (earlier calls with this contact); not added to the prompt, a pre-call function must fill a placeholder | Follow-ups, repeat callers | `agentMemory`, `cku agents memory` | `callkaro-voice-agents` |
| Followup / auto reschedule | Adapt flow from history; reschedule on "call later" | Callback-heavy flows | `followup`, `auto_reschedule` | `callkaro-voice-agents` |
| Call transfer | Cold or warm transfer to a human | Escalation, hot leads | transfer function, `warm_transfer` | `callkaro-functions` |
| Voicemail | Leave a dynamic or custom message | Outbound where voicemail is common | `voicemail_msg`, `voicemail_custom_msg` | `callkaro-voice-agents` |
| DTMF collection | Caller types digits on keypad | OTP, PIN, pincode | `dtmf_collection_enabled` + `collect_digits_via_dtmf` | `callkaro-voice-agents` |
| Noise | Background ambience; caller noise cancellation | Ambience on, cancellation on (strength 0.8) | `bgNoise*`, `noise_cancellation*` | `callkaro-voice-agents` |
| Time limit, disconnect timeout | Hard caps | Size from script length | `time_limit`, `hold_disconnect_timeout` | `callkaro-voice-agents` |
| IVR nodes | TTS + DTMF menu before the LLM (pathway); keys 0-9, `*` and `#` | Language menu, consent gate, routing | `node_type: "ivr"` | `callkaro-voice-agents` |
| End Call nodes | Hang up at once, nothing spoken (pathway) | Terminal target for IVR routes | `node_type: "end_call"` | `callkaro-voice-agents` |
| Wait nodes | Timed silence after an IVR route (pathway) | Let a lookup finish before the LLM node; space announcements | `node_type: "wait"`, `wait_config` | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| Knowledge bases | Documents searched mid-call, with per-KB when-to-use, top-k, similarity | Reference material too big for the prompt | `knowledges`, `knowledge_base_config.per_kb`, `cku kb` | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| WhatsApp from voice | Send templates during or after calls; bridge WhatsApp replies into the live call (`linkToCall`) | Share links or documents; let a caller type details mid-call | WhatsApp configurations | `callkaro-whatsapp` |

## Voice agent: functions and post-call

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| Pre-call functions | Run before the call, fill placeholders | Anything knowable before dialling | functions, type pre-call | `callkaro-functions` |
| On-connected functions | Run when the call connects | Timers, connection-time data | functions | `callkaro-functions` |
| In-call functions | Tools the model calls | Live lookups, bookings | functions + `function_calling_snippet` | `callkaro-functions` |
| Post-call functions | Run after the call | CRM writes, branching delivery | functions | `callkaro-functions` |
| `x_call_history` | Past call data inside functions | Logic based on earlier attempts | function runtime | `callkaro-functions` |
| Post-call variables | Structured fields extracted after each call | Every output the business needs | `post_call_variables`, `post_call_strategy` | `callkaro-post-call` |
| Run Post-Call (dry run) | Re-run post-call on an existing call 1-10 times, writes nothing | After every post-call change; check stability | Prompt Tune page | `callkaro-post-call` |
| Webhook | Call-ended payload to your URL | Push results to your system | `webhook`, `webhook_headers` | `callkaro-webhooks` |

## Routing and testing

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| Standard A/B | Percentage split across versions per language | Compare two scripts on live traffic | `abTestEnabled`, `abTestVersions` **(agent)** | `callkaro-voice-agents` |
| Advanced A/B rules | IF / ELSE IF / ELSE on call metadata, returns version or language | Route by city, plan, language | `advancedAbTestRules`, `cku agents ab-advanced --rules` **(agent)** | `callkaro-voice-agents` |
| Advanced A/B JavaScript | `route(context)` function, may call your APIs | Logic rules cannot express; CRM lookups | `advancedAbTestMode: "js"`, `advancedAbTestJsCode`, `--test` dry run **(agent)** | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| Simulations | Scripted test conversations with a grader | Every change before publishing | `cku sim` | `callkaro-qa-framework` |
| Chat simulations | Same for chat agents | Chat agent changes | `cku chat-sim` | `callkaro-chat-agents` |
| Prompt tuning / Debug | Replay a call from a turn, sample 10 responses | Fixing one bad turn | Prompt Tune page | `callkaro-agent-review-debug` |
| Browser test calls | Test from the builder; starts agent after recording is live by default | Quick checks; recordings with the opener intact | builder panel | `callkaro-voice-agents` |
| Demo and test links | Shareable links to try an agent | Client demos | `cku agents demo-link`, `cku chat-agents test-link` | `callkaro-cli` |

## Calling and numbers

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| Outbound call API | One call with metadata, schedule, retries | Event-driven calls from your system | `POST` outbound call | `callkaro-calls-api` |
| Campaigns | Group calls under a `batch_id`; a `data` array places up to 5,000 calls in one request (bulk route) | Bulk calling over API | campaign API | `callkaro-calls-api` |
| Batch calls | CSV upload with trials and next-trial retries | Ops-run bulk lists | `cku batches` | `callkaro-calls-api` |
| Scheduled calls | Calls queued for a time | Callbacks at a set time | schedule calls | `callkaro-calls-api` |
| Call window / pause / clear | Global or per-agent calling hours and queue controls | Compliance hours, stopping a bad campaign | Ongoing Calls, `cku ongoing` | `callkaro-calls-api` |
| Phone numbers | Buy, assign, verify, spam flags, DND list | Every outbound agent | `cku numbers` | `callkaro-widget-integrations` |
| Outbound number strategies | Ordered rotation of up to 10 numbers with hours, days, caps; one **super strategy** per account covers every agent without its own | High-volume outbound; spam flags; retries from a new number | `phoneNumberStrategyId` **(agent)**, `cku outbound-strategies`, `cku outbound-strategies super` | `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| Call History export | Excel with metadata columns and credit breakup (IVR, STT, TTS, LLM, call, analysis) | Cost per lead, audits | Call History, Export | `callkaro-calls-api` |
| Feedback | Flag issues on specific calls | Hand a bad call to the platform team | Feedback pages | `callkaro-agent-review-debug` |

## CRM, workflows, WhatsApp

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| CRM contacts and attributes | One record per number, shared by voice, chat and workflows | Store lead data agents and workflows read | `cku contacts` | `callkaro-workflows` |
| Workflows | Graph of calls, waits, WhatsApp, API calls, conditions per contact | Multi-touch cadences | `cku workflows` | `callkaro-workflows` |
| Workflow versions | Draft, publish, delete versions; contacts keep their start version | Changing a workflow with contacts running | `--version-id`, `create-version`, `publish` | `callkaro-workflows` |
| Workflow A/B | Rules, JS or traffic split across workflow versions | Testing a cadence change | `cku workflows ab*` | `callkaro-workflows` |
| Workflow trigger window | IST days and hours every step obeys | WhatsApp/API steps in business hours | `triggerWindow` on `start` | `callkaro-workflows` |
| WhatsApp templates, campaigns, inbox | Meta templates, bulk sends, live inbox and handoffs | WhatsApp outreach and human takeover | `cku whatsapp`, `cku inbox` | `callkaro-whatsapp` |
| WhatsApp stats, contact messages | Campaign/template stats; a contact's message history | Reporting, debugging a conversation | `cku whatsapp` stats, contact messages | `callkaro-whatsapp` |
| Integrations | HubSpot, LeadSquared auto-calls; AI Sensy, Heltar WhatsApp | CRM-triggered calling | Integrations | `callkaro-widget-integrations` |

## Chat agents and widgets

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| Chat agents | WhatsApp/Instagram agents: system prompt or flow (Advanced) | Text channels | `cku chat-agents` | `callkaro-chat-agents` |
| Chat Center Workflow | No-LLM code/condition steps in front of a chat agent | Spam, limits, button routing | chat workflow | `callkaro-chat-agents` |
| Omni widget | One site widget for chat, voice calls, call-back; widgets export and import (dashboard, Dec 2026; no CLI or docs yet) | Website lead capture; copy a widget between accounts | `cku widgets` | `callkaro-widget-integrations` |
| Omni options | Pre-chat form (name, phone), launcher styling, minimise, live captions, PDF reading, console preview, Widget Activity | Configure per site | widget editor | `callkaro-widget-integrations` |
| Voice widget / chat widget | Older single-purpose widgets | Existing installs | widget pages | `callkaro-widget-integrations` |

## Monitoring and quality

| Feature | What it is | Use when | Where | Skill |
|---|---|---|---|---|
| AI Auditor | Automatic call review against a strategy | Ongoing quality checks | `cku audit`, audit reports | `callkaro-ai-auditor` |
| KPI Manager | Business metrics linked to agents, daily RCA, scheduled reports | Finding why a number moved | `cku kpi` | `callkaro-kpi-manager` |
| Alerts (Intadmin) | Rules that watch one metric per bot (latency, failures, connect/conversion rate, credits, AI Auditor accuracy, SSL expiry) and mail FDEs on a breach; History tab of incidents; checker every 5 min | Catch a broken or slow bot before the client does | Intadmin > Alerts, `cku admin alerts` | `callkaro-cli` |
| Status tab (Intadmin What to Watch) | Service and subdomain status, SSL expiry | Checking whether an outage is platform-wide | Intadmin What to Watch > Status | none |
| Test call statistics | Cost, Selling Price and Latency cards with breakdowns, plus Call Logs, for a test call | Judge a version's speed and cost before shipping | test call page | `callkaro-qa-ops` |
| Call monitoring filters | Filter calls by recording URL (Dec 2026, no docs page yet) besides the usual fields | Find the call behind a shared recording link | Call monitoring dashboard | `callkaro-calls-api` |
| Monitor Bots tab | Leads, revenue, cost, latency by account/agent/version; pre-post comparison | Judging whether a version change helped | Monitor, Bots tab | `callkaro-funnel-report` |
| Analytics | Call and conversion analytics | Funnel reporting | `cku analytics` | `callkaro-funnel-report` |
| Team and roles | Members, roles, permissions | Access control | `cku team` | `callkaro-cli` |
| MCP server | Same operations for MCP clients | Using CallKaro from an AI client | https://mcp.callkaro.ai | `callkaro-mcp` |

## How to keep this file useful

One row per feature, no dates or release notes. When a feature changes, edit its row and the owning
skill. New settings go in the owning skill (or `callkaro-voice-agents/REFERENCE-settings-playbook.md`)
first, then get a row here.
