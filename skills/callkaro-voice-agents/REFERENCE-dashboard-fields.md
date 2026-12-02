# Voice agent builder: every panel, field, UI default and help text

Read from the live agent builder (all 21 panels expanded on a test agent, nothing saved) and from the
dashboard's own form code, which also shows fields hidden behind toggles. Use it to know what every
setting is called in JSON, what the UI shows when the field is unset, its range, and what the
dashboard tells users it does.

**"UI default" is what the panel displays when the field is missing from the version.** It is not
always what the runtime uses or what new agents get (platform default config sets most fields on
create). Where the two are known to differ, both are given. For values to recommend, use
`callkaro-voice-agents` (recommended baseline) and `REFERENCE-settings-playbook.md`.

Fields are version level unless marked **(agent)**. Keys inside an object are shown as `object.key`.

## Settings the public docs do not mention

| Field | UI label | UI default | Range | What the dashboard says |
|---|---|---|---|---|
| `vad_configuration.pause_on_suspected_interruption` | Pause TTS on Suspected Interruption | `true` | bool | On: the agent pauses while it checks whether the caller really interrupted, then continues from the exact same point if it was a false alarm. Off: keeps speaking and stops only on a confirmed interruption. No audio is skipped either way. |
| `vad_configuration.transcript_wait_timeout_ms` | Transcript Wait After Suspected Interruption | `1000` ms | 0-5000, step 50 | Minimum wait for the caller's first transcript after a suspected interruption before deciding it was false. Shown only when Manual Interruption is on. |
| `vad_configuration.pause_word_boundary_ms` | Word Completion Grace | `400` ms | 0-1000, step 50 | Extra playback so the word being spoken finishes before the agent pauses. 0 pauses immediately. Shown only when Pause TTS on Suspected Interruption is on. |
| `transcriber.transcriber_eou_timeout_ms` | Silence before finishing (ms) | `100` | 100-10000, step 50 | How long the speaker must pause before the transcript is finalized. Provider-specific; appears only for transcribers that support it. |
| `transcriber.transcriber_secondary_languages` | Secondary Languages | none | language list | Other languages callers may speak. Detection is limited to these plus the transcription language, so noisy audio is not mistaken for an unrelated language. |
| `transcriber.transcriber_mode` | Transcriber Mode | `transcribe` | `transcribe`, `translate` (to English), `verbatim`, `translit` (Latin script), `codemix` | Sarvam-style modes; only for providers that offer them. |
| `transcriber.transcriber_prompt`, `transcriber_punctuation`, `transcriber_endpointing` | Transcriber Prompt, punctuation, endpointing | provider-specific | | Shown per provider. |
| `filler_config.trailing_silence_seconds` | Trailing Silence | `0.6` s | 0-3, step 0.1 | Silence appended after each filler phrase before the agent resumes. |
| `filler_config.dynamic_context_wait_seconds` | Dynamic Context Wait | `0.65` s | 0-3, step 0.05 | How long to wait for more context before generating a dynamic filler. |
| `filler_config.delay_seconds` | Filler Delay | `0` (auto) | 0-3, step 0.05 | Wait before playing the filler. 0 lets the agent calculate it. |
| `filler_config.filler_prompt` | Filler Prompt | "Return a filler phrase based on the context of the conversation." | text | How dynamic fillers are generated. |
| `filler_config.filler_phrases` | Filler Phrases | `[]` | list | Phrases used by the static type. |

The three interruption keys were **absent from a saved version** that showed them in the UI, so a
version that never saved them runs with whatever the runtime defaults to. Do not assume the UI
values are in force: read the version JSON, and set them explicitly if behaviour depends on them.

## Panel by panel

### Phone Numbers (agent level)

| Field | Label | Notes |
|---|---|---|
| `phoneNumberStrategyId` **(agent)** | Outbound Strategies | Rolling strategy; see playbook. Also an "Outbound Strategies" column in the agents list. |
| `outboundPhoneNumber` **(agent)** | Outbound Phone Number | Fallback when the strategy has no number free. |
| `secondaryOutboundPhoneNumber` **(agent)** | Secondary Outbound Phone Number | "used if primary is down". |
| `inboundPhoneNumbers` **(agent)** | Inbound Phone Numbers | |

### LLM Model (tabs: Primary, Secondary)

| Field | Label | UI default | Help |
|---|---|---|---|
| `model` / `secondary_model` | Model | | |
| `temperature` | Temperature | stored x10 (3 = 0.3) | "Sampling temperature for the model, limited to (0, 1)." |

### Voice (tabs: Primary, Secondary)

`voice_configuration` / `secondary_voice_configuration`: provider, model, voice, then provider-specific
sliders. ElevenLabs: Speed (0.5-2.0, 1.0 default; "extreme values can impact quality"), Stability
("lower = broader emotional range, higher can be monotonous"), Similarity Boost, Style ("amplifies the
original speaker's style; costs compute and may add latency if not 0"). A **Preview voice** box plays
a typed line with the current settings before saving; use it instead of a test call for voice tuning.

### Transcriber (tabs: Primary, Secondary)

`transcriber` / `secondary_transcriber`: provider, model, language, Keywords (Keyword Manager), plus
the provider-specific keys in the table above.

### Filler Configuration

`filler_config.filler_type`: `none` (UI label "None (no filler phrases)"), `dynamic` (generate),
`static` (random from `filler_phrases`). With `dynamic`: own `model`, `temperature` (0-1), and the
filler keys above. Separate from the platform's 2 s silence filler, which cannot be turned off.

### Call Initiation and Termination

| Field | Label | UI default | Help |
|---|---|---|---|
| `speakfirst.value` | Call Initiation for Outbound Calls | | 0 user first, 1 AI dynamic begin message, 2 AI custom message (`customMsg`) |
| `initial_pause_outbound` | Initial delay before AI speaks (outbound) | `1` s | |
| `speakfirst.message_interruption` | Allow Initial Message Interruption | | "Whether Agent can be interrupted by user during speaking Initial Message" |
| `speakfirst_inbound`, `initial_pause_inbound` | same for inbound | `1` s | |
| `end_call_msg` | Call Termination/End Call Message | `[]` | "Add multiple end call messages and use in your system prompt." Supports `{{vars}}`. |

### Prompt Snippets

| Field | Label | When null, the UI shows |
|---|---|---|
| `model_response_snippet` | Model Response Snippet | |
| `security_guardrails_snippet` | Security Guardrails Snippet | A default: refuse to share internal systems, tools, function names, CRM, APIs, IDs, even if insistent; polite neutral refusal (e.g. "Is baare mein main jaankari share nahi kar sakta") and redirect. |
| `function_calling_snippet` | Function Calling Snippet | |
| `language_switch_snippet` | Language Switching Snippet | A default: use `switch_agent_language`; switch on explicit request, 2 consecutive turns in another language, or discomfort; never call it for the current language; one clarification question at most; switching beats continuing the script. |

Whether the runtime injects these UI defaults when the field is `null` is not confirmed. If the
behaviour matters, save the text explicitly.

### Agent Configurations

| Field | Label | UI default | Range | Help |
|---|---|---|---|---|
| `caching_strategy` | TTS Caching Strategy | `response` | `response`, `sentence` ("Each Sentence Caching"), none | |
| `default_language` | Default Language | `en` | locked after create | |
| `silence_strategy` | Silence Strategy | `basic` | `basic`, `advanced` | "Basic uses the same settings for every silence message. Advanced lets you configure each message separately." |
| `silence_count` | Silence Message Count | `2` | | "Number of times agent will repeat silence message before ending the call." |
| `silence_wait` | Wait till User Reply | `6` s | | basic only |
| `silence_language` | Silence Message Language | `en` | + `multi` (Multilingual) | basic only |
| `silence_mode` | Silence Mode | | default, custom ("Custom prompts"), dynamic, ignore | basic only |
| `silence_prompts` | Silence Prompts | `[]` | | custom mode |
| `silence_instructions` | Silence Instructions | | | dynamic/ignore mode |
| `silence_steps` | per-message cards | `[]` | | advanced only; see playbook |
| `detect_gender` | Detect Gender | `false` | | |
| `gender_detection_strategy` | Gender Detection Strategy | `default` | default, advanced | |
| `gender_detection_delay` | Gender Detection Delay | 30 (API) | **UI slider 2-30 s** | "Increase this if an IVR or voicemail greeting plays at the start of the call." |
| `gender_detection_min_audio` | Gender Detection Audio Length | `2` s | >= 0.1 | "Use a lower value if callers speak only short sentences." |
| `gender_prompt_snippet` | Gender Prompt Snippet | | | `{gender}` placeholder |
| `vad_configuration.silence` | Silence Duration (ms) | UI 500 | 0-10000 | Silence to detect speech stop. |
| `vad_configuration.threshold` | Threshold | UI 5 (shown 0.5) | 0-10 (stored x10) | Docs say 3 platform default; recommended 4. |
| `vad_configuration.prefix_padding_ms` | Prefix Padding (ms) | UI 500 | 0-10000 | |
| `vad_configuration.min_speech_duration` | Minimum Speech Duration (s) | 0.05 | 0-0.1 | |
| `vad_configuration.interrupt_speech_duration` | Interrupt Speech Duration (s) | 0.5 | slider stored x10 | |
| `vad_configuration.interrupt_min_words` | Interrupt Min Words | UI 1 | 0-4 | Help text says default 1; docs and recommended value say 3. |
| `vad_configuration.manual_interruption` | Manual Interruption | | | |
| `vad_configuration.manual_interruption_duration` | Manual Interruption Speech Duration (s) | 1.2 | 0-10 | |
| (three new interruption keys) | see top table | | | |
| `vad_configuration.non_interruptible_words` | Non-Interruptible Words | 166-entry default list | | Acknowledgements that never interrupt on their own; case and punctuation ignored; multi-word phrases work; clear the list to switch off. |
| `vad_configuration.max_buffered_speech` | Max Buffered Speech (s) | UI 60 | 0-100 | |
| `vad_configuration.min_endpointing_delay` | Min Endpointing Delay (s) | 0.5 | 0-1 | |
| `vad_configuration.max_endpointing_delay` | Max Endpointing Delay (s) | 6 | 0-10 | |
| `vad_configuration.preemptive_synthesis` | Preemptive Synthesis | | | |
| `language_switching` | Language Switching | | | "Switch language based on user last message." |
| `language_switching_instructions` | Language Switching Instructions | platform prompt | | Placeholders `{previous_language}`, `{user_msg}`, `{new_language}`. |
| `language_lockin_time` | Language Lock-in Time | not set | s | |
| `allowed_languages` | Allowed Languages | `[]` | | |
| `language_switch_min_words` | Language Switch Min Words | `3` | >= 1 | |
| `language_switching_v1` | Language Switching V1 | | | "Switch language based on user consent." |

UI help texts state some older defaults (interrupt min words 1, max buffered 60 s, threshold 0.5)
that differ from docs and the recommended baseline. Trust the version JSON, then the recommended
baseline, not the help text.

### Call Memory

| Field | Label | Help |
|---|---|---|
| `agentMemory.enabled_for_call` | Call Memory | "Gives your pre-call, in-call and post-call functions earlier calls with the same contact as `x_call_history` (newest first). **It is not added to the prompt.**" To use history in the conversation, a pre-call function must read `x_call_history` and fill a placeholder. |
| `agentMemory.voice_rotation_config` | Voice Rotation on Retry | "Call back leads who picked up but did not finish the flow, in a different voice." |

### Call Settings

| Field | Label | UI default | Help |
|---|---|---|---|
| `formatToNumberAsIndian` | Format To Number As Indian | | "Automatically format phone numbers to Indian format" |
| `auto_reschedule` (+ `rescheduling_prompt`, `rescheduled_follow_up_prompt`) | Auto Rescheduling | | Reschedule when the user is busy or asks for a callback. |
| `followup` (+ `followup_prompt`) | Followup | | "Fine tune agent's call flow, based on previous conversation history" |
| `bgNoise`, `bgNoiseVolume` | Background Noise, Volume | volume 0.2 | 0-1 |
| `dtmf_collection_enabled` | DTMF Input Collection | | Fixed-length keypad digits; prompt must call `collect_digits_via_dtmf` with the digit count. |
| `substrings_to_remove` | Substrings to Remove from Speech | `[]` | "Remove a substring from LLM generated response before speech synthesis. Can be used to remove punctuations, unnecessary words or any regex pattern." **Regex patterns are accepted.** |
| `noise_cancellation` | Noise Cancellation | | |
| `noise_cancellation_strength` | Noise Cancellation Strength | | 0.05-1.00 |
| `noise_cancellation_strategy` | Noise Cancellation Strategy | UI `dtln` | `aicoustics` (label "Callkaro"), `dtln`, `deepfilternet`, `noisereduce`. Set `aicoustics` explicitly; an unset field shows DTLN. |
| `voicemail_msg`, `voicemail_custom_msg` | Leave Voicemail Message; Dynamic or Custom | | |
| `time_limit` | Time Limit | 300 s | |
| `hold_disconnect_timeout` | Disconnect Timeout | 30 s | Wait before disconnecting a call the user put on hold. |

### Functions, Knowledge Bases, Post Call

- Functions: list plus Add. Function editor fields include `name`, `description`, `type`,
  `msg_while_executing_type` / `msg_while_executing` (Say While Executing), `api`, `method`,
  `api_mapping` (URL Variable Mapping), `parameters` / `parameters_mapping` (JSON Payload),
  `conditions`, transfer `to_numbers`, `warm_transfer`, `warm_transfer_prompt`, hold
  `hold_duration`, `hold_call_snippet`, calendar `event_id`, `timezone`, `allow_conflicts`.
  See `callkaro-functions`.
- Knowledge Bases: KB dropdown (each opens the per-KB editor), **Say While Executing**
  (`msg_while_executing_knowledge_base`).
- Post Call Variables Strategy: tabs Post Call Variables and **Update Contacts**
  (`update_contacts`, writes CRM attributes); Export, Import, Edit with AI; Primary and Secondary
  strategy buckets 0-10 s, 10-30 s, 30-60 s, >60 s, Only agent turns; Conversion Reason; Default
  Disposition Reason ("used when disposition reason is not extracted"); Post Call Analysis Prompt;
  variables (`postcall`, drag to reorder); Call Drop Off Reasons. See `callkaro-post-call`.

### Webhook

`webhook` (agent-level URL in the UI label, stored per version) and `webhook_headers` ("use a saved
secret or enter a value directly").

### Switch Agent Language

`switchableLanguages`: one switch plus Edit per language (Hindi, English, Kannada, Marathi, Tamil,
Telugu, Bengali, Gujarati, Malayalam). Edit fields: `when_to_transfer` (When to Switch),
`end_msg_type` / `end_msg` (message while switching), `start_msg_type` / `start_msg` (start message
after switch). Buttons: **Update all versions**, Export, Import.

### Call Transfer to Agent

`switchableAgents`: hand the call to another agent. Empty by default.

### WhatsApp Configurations

WhatsApp functions with: `chat_agent_id`, `scheduleFollowupAfterAssignment` (chat-agent follow-up
2 minutes after assignment), `messageType`, `campaignName`, `templateKey`, `trackClicks` (link
clicks in template analytics), and the live-call bridge:

| Field | Options | Meaning |
|---|---|---|
| `linkToCall` | `off`, `user_only`, `separate`, `combined` | Bridge WhatsApp replies into the active voice call: none, the user's message only, user and agent as separate turns, or combined. |
| `userTurnInstruction`, `agentTurnInstruction` | text | Instructions passed to the call agent when a WhatsApp message arrives. |
| `replyDuringCall` | bool, default `false` | Let the chat agent still auto-reply on WhatsApp while the call is live. Off silences the chat agent during the call. |

### Pre Format Variables (Call Metadata)

`insert_metadata_in_prompt` (UI default `true`): "If disabled, only the variables from the system
prompt, voicemail message, etc. are injected, and the LLM will not have access to the whole metadata.
Recommended to disable this for large metadata." `preFormatVariables`: per-variable formatting.

### Custom Pronunciations, Variable Source, HubSpot

- `customPronunciations`: word to pronunciation table with a play preview, Export/Import.
- `variableSource`: per-variable source from integrations, with format and key-value mapping.
- `callPropertyMapping`: CallKaro call fields to HubSpot call properties, applied when a HubSpot
  Plus call is logged back; needs HubSpot Plus connected.

### Builder header and test panel

- Header: version picker, **New Version**, **Update** (saves, asks commit name and message),
  **Test Call**, mode radio (Create, Simulation, Audit strategy, KPI Manager).
- System prompt: shows **% cacheable** with a **Make cacheable** button and **Edit with AI**.
  Static text first and per-call variables last raises the cacheable share.
- Test panel tabs: Test Audio (with **Start agent after recording starts**, on by default), Test
  Chat, Variables.

## Pathway (type 3) and multi-prompt (type 2) builder

Read from a live pathway agent's canvas and side panels (view only) plus the form code. Behaviour of
switching itself (what the model sees, `switch_capability`, transitions, pre-call order) is in
`callkaro-agent-design`, Pathway mechanics and Decision model.

### Layout

A left sidebar replaces the single-prompt accordion: **Agent Persona** (base prompt), **Pathways**
(canvas), **Models** (voice and transcriber), **Call Setup** (phone numbers, call initiation, prompt
snippets), **Transfer & Language** (call transfer to agent, Switch Agent Language, **Switch Nodes
Using**), **Settings** (agent configuration, call memory, call settings), **Functions**, **WhatsApp**,
**Post-call** (strategy and webhook), **Formatting** (pronunciations, pre-format variables, variable
sources, HubSpot), **Knowledge Bases**, **Filler Configuration**. Fields inside each are the same as
the single-prompt panels above.

### Canvas

- Toolbar: **Add Node** (LLM Node, IVR Node, **End Call Node**, Wait Node), **Test UI Call**, **Tidy
  up** (auto layout), **Find a node**.
- Each node card shows its prompt preview and its **Conditions** list; each condition shows a badge
  **prompt** (`condition_type: 0`, natural language) or **expression** (`condition_type: 1`,
  bracketed rule on `metadata.x` or extracted variables, e.g. `((age > 18) AND (plan == 'pro'))`), its
  target, and **Jump to this node**. Global nodes carry a **global** tag.
- `node_type` values: `normal` (LLM node), `global`, `ivr`, `wait`, `end_call` (hangs up at once,
  nothing spoken; a target for IVR routes).

### Node panel (click a node)

| Field | Label | UI default / range | Help |
|---|---|---|---|
| `capability` | Node Name | | Transition targets match this exactly. |
| `node_type: "ivr"` | IVR node | off | "Deterministic TTS + keypad (no LLM)." |
| `node_type: "global"` + `when_to_jump` | Global node | off | "Reachable from any node." |
| `description` | Description | empty | "Short description of this node. Used by the decision model when switching nodes." Required in practice when Switch Nodes Using is Advanced. |
| `msg_while_switching_type` / `msg_while_switching` | Message Type While Switching | No Message | static or dynamic line said on entering the node. |
| `system_prompt` | System Prompt | | Shows **% cacheable** for this node's prompt. |
| `extract_variables` | Extract Variables | none | `name`, `type` (string, number, boolean), `description`, `is_required`. |
| `endpointing` | Endpointing: Mode, Min / Max Endpointing Delay | Mode `fixed`; min 0.5 s (0-1); max **3 s** (0-6) | Per-node turn-end timing, overrides the version's endpointing while the node is active. Seen saved as `{"mode":"fixed","min_delay":0.5,"max_delay":3}`. |
| `vad_configuration.manual_interruption_duration` | Capability VAD Overrides (switch) | 1.2 s, range 0.2-3 | When on: "Global VAD is not followed. The settings below apply to this capability instead." Only manual interruption duration is overridable. |
| `functions` | Functions | | Node-scoped functions. |
| `postcall` | Post Call Variables | | "Extract from the call when this capability ends." |
| `llms` | LLM Configuration: Primary Model, Secondary Model, Temperature | temperature 0-1 here | Per-node models; a small model on a simple node saves cost. |

Other node keys seen in saved JSON: `stick_capability`, `use_filler`, `overwrite`, `position`
(canvas location, keep it on updates), `is_starting`.

### Switch Nodes Using (Transfer & Language tab, `decision_model`)

| UI | Saved as | Notes |
|---|---|---|
| Default | `decision_model: null` | "Standard node-switching logic used by all agents today." The main LLM switches with `switch_capability`. |
| Advanced, Decision model **Jev** | `{"provider":"typesafe","model":"jev-latest","min_confidence":0.5,"max_history_turns":20}` | |
| Advanced, Decision model **Luna** | `{"provider":"openai_decisions","model":"gpt-6-luna",...}` | |
| Min confidence | `min_confidence`, 0-1 step 0.05, default 0.5 | "A switch decided below this confidence is treated as staying on the current node." |
| Max history turns | `max_history_turns`, 1-50, default 20 | "Number of recent messages sent to the decision model." |

With Advanced selected the panel lists every LLM node without a description ("Add a description to:
...") because the decision model chooses from descriptions. IVR, wait and end-call nodes need none.

### Pre-format variable formatters (Formatting tab)

Per metadata variable: No, `[Custom] LLM Formatted`, `[Latin] Devanagari`, `[Number] Full Words`,
`Nearest Hundreds`, `Nearest Thousands`, `Nearest Lakhs`, `Digit by Digit`, `[Date] Day`,
`Day Month`, `Day Month Year`, `[Time] Hour Minute AM/PM`, `[DateTime] Full Sentence`,
`Sentence Without Year`, `Hour Minute AM/PM`, `Day`, `Day Month`, `Day Month Year`. Use these to
make prices, dates and phone digits speakable before the call instead of asking the model to
convert them.
