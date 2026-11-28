# CallKaro function runtime: what custom function code can see and use

This describes the environment that custom function code (pre-call, in-call, post-call) runs in on a
CallKaro voice agent. It was measured by logging from inside a function on a real call, not read from
documentation. Anything not measured is marked UNVERIFIED. The platform changes, so re-measure with the
recipe at the bottom before relying on a detail.

## Seeing output from a function

- `logger.info(...)` reaches the call log (`cku calls logs <id>`, or the log blob). The line prefix shows
  `[<string>:N]`, where N is the line inside the function body.
- A bare `print(...)` did not show up in the call log. Use `logger.info`. UNVERIFIED whether `print` lands
  in some other sink.
- `logger` is already bound in function code. No import is needed.
- The platform logs `Successfully executed pre-call function <name> for capability <cap>` for each pre-call run.

## Runtime

- CPython 3.12, Linux container on Kubernetes, working directory `/app`.
- About 4,700 modules loaded, 300 distinct top-level packages.
- Importable and confirmed: `os sys json re time datetime asyncio aiohttp httpx requests pytz numpy pandas`
  and `livekit.agents`. Also loaded: `openai pymongo redis rapidfuzz phonenumbers geopy num2words
  number_parser humanize pydantic jinja2 jwt cryptography soundfile onnxruntime PIL PyPDF2 sentry_sdk
  loguru tenacity`.
- Platform packages: `utils` (at `/app/utils`), `core`, `models`, `tools`, `entrypoint`.
- Only the first `def` in a function body runs, so nest helpers inside it. Import inside the function body.

## Pre-call functions

Signature: `async def name(metadata: dict, system_prompt: str) -> str`. Return the (edited) prompt.

- They run once per capability at call start, not only when the model switches into it. A single call
  executed one pre-call function 7 times within about 7 seconds: once per capability, once with an empty
  prompt, and once on the merged prompt. Keep pre-calls idempotent and cheap.
- `metadata` is a dict of the call metadata plus keys written by earlier pre-calls. Values keep their Python
  types (an int stays an int).
- `system_prompt`:
  - on capability entry it is a real `str`;
  - on the merged/base run it is a `CapabilitySystemPrompt` object, not a `str`. Calling `.split()` on it
    raises and fails every call (`PRE_CALL_FN_FAILED`). Guard with `isinstance(system_prompt, str)` or use
    `str(system_prompt)`;
  - it can also be an empty string. Do not assume it is non-empty.
- A pre-call function with `update_call_data=True` writes back to the call data and needs 2 positional args.

### Names already bound in a function's globals (60)

`Any, Attachment, BrokenResourceError, ClosedResourceError, Config, EmailSender, JobContext, List,
RunContext, asyncio, datetime, function_tool, fuzz, httpx, json, logger, logging, math, mcp, num2words,
pytz, re, timedelta, x_secrets`, plus platform helpers:

| Helper | Looks like |
|---|---|
| `convert_to_words`, `num2words`, `year_to_words`, `iso_to_human`, `get_local_time` | number and date to words |
| `get_hubs`, `get_hubs_as_string`, `get_hub_location`, `get_nearest_hub_city`, `get_cities_in_state` | hub and city lookups |
| `get_colors_for_filter`, `get_seating_capacity_for_filter` | catalogue filters |
| `send_email`, `EmailSender`, `Attachment` | email sending |
| `call_mcp_tool`, `ensure_mcp_initialized`, `reset_mcp_server`, `mcp_session_ready` | MCP tools from a function |
| `add_functions_called`, `check_functions_called` | read and write the `functions_called` log |
| `get_job_context`, `set_x_secrets`, `x_secrets` | job context and secrets |
| `custom_llm_completion` | one-off LLM call |

Signatures were not captured: run `inspect.signature` on a helper before calling it. `json` appears in the
globals list, but `json` has been reported unbound in a custom pre-call, so confirm with a bare
`json.dumps(...)` before depending on it, or `import json` inside the function.

### `utils.format_utils` (importable)

`latin_to_devanagari, detect_language_code, get_language, language_code_map, language_unicode_ranges,
number_digit_by_digit, num_to_word, convert_single_value, custom_format, assign_pre_format_variables,
apply_formatted_metadata, remove_punctuations, time_map, DIGIT_WORDS, year_to_words, convert_to_words,
iso_to_human, get_local_time, custom_llm_completion`.

### Other `utils` modules present

`agent_utils, call_utils, capability_utils, chat_message_utils, city_wise_hubs, config, contact_utils,
credit_utils, database, email_utils, error_handler, file_utils, get_best_llm, get_best_stt, location_utils,
mail_utils, openai_utils, prompt_snippets, secrets_utils, socket_notifier, tts_cache, webhook_utils,
whatsapp_utils`, and some client-specific modules. Contents not inspected.

## Connection hook (`JobContext`)

Advanced `on_connected` functions get `JobContext`, not `RunContext`. On the inspected runtime, `ctx.primary_session` returns the session once it has started and raises `RuntimeError` if none is registered. Resolve `session.current_agent` when a delayed action fires. Copy `agent.chat_ctx`, add a separate internal message, then await `agent.update_chat_ctx(...)`. The base instructions stay separate. Verify custom-function save support, provider handling, and persistence after node or language switches. See `callkaro-functions/TEMPLATES.md` for a timed example.

## In-call functions

Signature: `async def name(ctx: RunContext, arg: type = default) -> dict`.

`ctx` is a livekit `RunContext` with: `session`, `speech_handle`, `function_call`, `userdata`,
`disallow_interruptions()`, `wait_for_playout()`.

- `ctx.function_call`: `FunctionCall` with `name`, `arguments` (a JSON string), `call_id`, `created_at`, `id`.
- `ctx.userdata` and `ctx.session.userdata`: a dict that holds only platform plumbing (recording and
  dual-STT state such as `executing_fn_tool`, `received_recording`, `processed_recording`,
  `bvc_recording_finalize`, `dual_stt_*`, `audio_sidecar_finalize`). It does not carry call metadata. Call
  metadata is not reachable through `ctx`: pass needed values as function arguments, or have a pre-call
  compute them into the prompt.
- `ctx.speech_handle`: `id`, `interrupted`, `allow_interruptions`, `num_steps`, `scheduled`, `chat_items`,
  `input_details`.
- Output that is not JSON is parsed with `ast.literal_eval` and logged with a warning. Return a dict.
- Each tool call is logged twice by the platform (a self-log and a platform log). That is a logging
  artifact, not double execution.

### `ctx.session` (livekit `AgentSession`)

Methods: `say, generate_reply, interrupt, update_agent, update_options, shutdown, aclose, drain, run, start,
clear_user_turn, commit_user_turn, wait_for_inactive, emit, on, off, once`.
Properties: `history` (ChatContext), `current_agent`, `current_speech`, `agent_state`, `user_state`,
`options`, `output`, `input`, `room_io`, `usage`, `tools`, `turn_detection`, `userdata`, `conn_options`.

Signatures:

```
say(text, *, audio, allow_interruptions, add_to_chat_ctx=True) -> SpeechHandle
generate_reply(*, user_input, instructions, tool_choice, tools, allow_interruptions, chat_ctx, input_modality='text') -> SpeechHandle
interrupt(*, force=False) -> Future
commit_user_turn(*, transcript_timeout=2.0, stt_flush_duration=2.0, skip_reply=False) -> Future[str]
clear_user_turn() -> None
shutdown(*, drain=True) -> None
update_options(*, endpointing_opts, turn_detection, min_endpointing_delay, max_endpointing_delay) -> None
update_agent(agent) -> None
```

- `session.say(...)` speaks a line from code, so a function can deliver a fixed line itself.
- `session.history` is the live conversation, so a function can count what has actually been said.
- `session.llm`, `stt`, `tts` and `vad` read `None`; the models live on the agent (see below).
- `session.update_options` takes endpointing and turn-detection options only. It does not take interruption
  or VAD options.

### Session options in force

`turn_handling`: endpointing mode `fixed` with min and max delay; interruption block (enabled, `min_duration`,
`min_words`, `resume_false_interruption`, `false_interruption_timeout`); `turn_detection` (`vad`);
`preemptive_generation` (enabled, `preemptive_tts`, `max_speech_duration`, `max_retries`). Also
`max_tool_steps`, `user_away_timeout`, `tts_text_transforms` (markdown and emoji filters), `aec_warmup_duration`,
`ivr_detection`, `clear_buffer_if_not_interrupted`.

The agent-level `vad_configuration` keys `interrupt_speech_duration` and `interrupt_min_words` were observed
to land in `turn_handling.interruption` (`min_duration` and `min_words`), even though the log marks some
older keys deprecated. Observed on one version across two calls: likely, not proven for every key.

### `ctx.session.current_agent` (the platform agent class, 103 attributes)

- Tools it exposes are the agent's functions plus the capability-switch tool. Capability-scoped functions
  appear only while their capability is active.
- Language: `_current_lang, _allowed_languages, _language_switching, _language_switching_instructions,
  _lang_locked, _locked_lang, _lang_lockin_time, _lang_lock_window_sec, _lang_switch_min_words,
  _lang_switch_open, _lang_detect_counts, _last_detected_lang, _detect_language, _detect_switch_language,
  _apply_language_switch, _finalize_language_lock, start_language_lock_timer, _maybe_update_tts_language,
  _tts_lang, _TTS_LANG_OPTIONS, _LANG_NAMES, _HINDI_MARKERS, _MARATHI_MARKERS, _SCRIPT_RANGES`.
- Fillers: `_filler_llm, _filler_phrases, _filler_runtime, _filler_type, _handle_filler, _pick_static_filler`.
- Turn and interruption: `allow_interruptions, turn_detection, interruption_detection, min_endpointing_delay,
  max_endpointing_delay, min_consecutive_speech_delay, on_user_turn_completed, _clean_transcript,
  _clean_transcript_event`.
- Models: `llm, stt, tts, vad, update_llm, _get_llm_name, _multi_stt_enabled`.
- Prompt and tools: `instructions, update_instructions, tools, update_tools, chat_ctx, update_chat_ctx`.
- Other: `dial_info, participant, set_participant, session_manager, _gender_detector, volume`.

All of this is callable from function code, which is a lever and a risk: it is platform internals with no
stability promise. Prefer documented behaviour, and use these for diagnosis unless a probe on a throwaway
version proves a call is safe.

Full attribute list (names only, `dir()` output):

```
_HINDI_MARKERS, _LANG_NAMES, _MARATHI_MARKERS, _SCRIPT_RANGES, _TTS_LANG_OPTIONS, _activity, _adjust_volume_in_frame, _adjust_volume_in_stream, _allow_interruptions, _allowed_languages, _apply_language_switch, _chat_ctx, _clean_transcript, _clean_transcript_event, _current_lang, _detect_language, _detect_switch_language, _filler_llm, _filler_phrases, _filler_runtime, _filler_type, _finalize_language_lock, _gender_detector, _get_activity_or_raise, _get_llm_name, _handle_filler, _id, _instructions, _interruption_detection, _is_english, _lang_detect_counts, _lang_lock_task, _lang_lock_window_sec, _lang_locked, _lang_lockin_time, _lang_switch_min_words, _lang_switch_open, _lang_switch_started_at, _language_lock_timer, _language_switching, _language_switching_instructions, _last_detected_lang, _llm, _locked_lang, _max_endpointing_delay, _maybe_update_tts_language, _mcp_servers, _min_consecutive_speech_delay, _min_endpointing_delay, _multi_stt_enabled, _multi_stt_last_user_end_ts, _on_gender_detected, _pick_static_filler, _stt, _stt_collector_indices, _stt_collector_tasks, _stt_deactivate_consumer, _tools, _tts, _tts_lang, _turn_detection, _turn_handling, _use_tts_aligned_transcript, _vad, allow_interruptions, chat_ctx, create, default, dial_info, id, instructions, interruption_detection, label, llm, llm_node, max_endpointing_delay, mcp_servers, min_consecutive_speech_delay, min_endpointing_delay, on_enter, on_exit, on_user_turn_completed, participant, realtime_audio_output_node, realtime_llm_session, session, session_manager, set_participant, start_language_lock_timer, stt, stt_node, tools, transcription_node, tts, tts_node, turn_detection, update_chat_ctx, update_instructions, update_llm, update_tools, use_tts_aligned_transcript, vad, volume
```

A leading underscore means internal.

### Agent method signatures

```
create(*, dial_info, ctx, chat_ctx=None, tools=None, vad=None, llm=None, filler_llm=None)   async, classmethod
update_llm(new_llm)                          async  "Update the LLM mid-call for non-realtime sessions"
update_tools(tools)                          async
update_instructions(instructions: str)       async  prompt objects must be flattened to str
update_chat_ctx(chat_ctx, *, exclude_invalid_function_calls=True)   async
on_user_turn_completed(turn_ctx, new_message)  async
on_enter() / on_exit()                       async
stt_node(audio, model_settings) / tts_node(text, model_settings) / llm_node(chat_ctx, tools, model_settings) / transcription_node(text, model_settings)
_detect_language(text, is_english) -> str | None            dominant Unicode script of the text
_detect_switch_language(text) -> str | None                 language if it qualifies for a switch
_apply_language_switch(lang)                 async  "Lightweight language switch: fetch new system prompt + tools only"
_maybe_update_tts_language(text)                            switch TTS language to match LLM text
_finalize_language_lock(reason)              async  lock by max selector detections, close other STT streams
start_language_lock_timer()
_clean_transcript(text) / _clean_transcript_event(event)    strip configured punctuation from transcripts
_handle_filler(filler_llm_ctx, new_message) / _pick_static_filler()
```

## Language, STT, TTS, LLM and turn handling

Measured by reading the objects, without calling any of them. Whether any of it can be changed mid-call is
UNVERIFIED (see "Open questions").

### STT (`agent.stt`, a livekit `FallbackAdapter`)

- Providers are tried in the configured order (primary, then fallback). `attempt_timeout` 10 s,
  `max_retry_per_stt` 1, `retry_interval` 5 s. `switch_to_next()` exists and the silence monitor uses it.
- Soniox (realtime websocket): the languages are passed as a `language_hints` list that equals the version's
  transcriber language list, with `language_hints_strict` true, plus a context object (`general`, `text`,
  `terms`, `translation_terms`). The stream is opened with `language=NOT_GIVEN`: languages travel as hints,
  not as a stream argument. The class has no `update_options`; it has `pause_all_streams` and
  `resume_all_streams`.
- Sarvam realtime: options `language`, `mode`, `stream_type`, `endpointing`, `sample_rate`, `prompt`; it has
  `update_options(language, stream_type, mode, endpointing, sample_rate, prompt, return_timestamps,
  vad_sot_threshold, vad_min_speech_ms, vad_min_silence_ms, vad_prefix_padding_ms)`.

### What the platform's own language switching does

State: `_language_switching`, `_allowed_languages`, `_lang_lockin_time`, `_lang_lock_window_sec`,
`_lang_switch_min_words`, `_lang_locked`, `_current_lang`, `_multi_stt_enabled`. On each user turn it runs the
detector and logs either a switch or "No qualifying language detected; keeping current language".

A switch changes the prompt, the tools and the TTS language. In the logs the platform never retargets the
Soniox stream itself: it relies on the `language_hints` list already covering every language. So the
transcriber language list is a configuration decision, not something the switch logic repairs. A list that
omits a language will transcribe a speaker of that language badly even if the prompt switches correctly.

### VAD

Silero on ONNX/CPU. Options: activation threshold, deactivation threshold, `min_silence_duration`,
`min_speech_duration`, `prefix_padding_duration`, `max_buffered_speech`, 16 kHz. `vad.update_options(...)`
takes those same six values.

### TTS (`agent.tts`, a `FallbackAdapter`)

Primary and fallback providers with `max_retry_per_tts` 2. Both observed providers have `update_options`:

- Sarvam: `model, target_language_code, speaker, pitch, pace, loudness, temperature, output_audio_bitrate,
  min_buffer_size, max_chunk_length, enable_preprocessing, dict_id, enable_cached_responses,
  send_completion_event, output_audio_codec`.
- ElevenLabs: `voice_id, voice_settings, model, language`, pronunciation dictionary locators.

### LLM (`agent.llm`, a `FallbackAdapter`)

`attempt_timeout` is 6 s when the primary is `callkaro/arjuna-2.5` and 10 s if either the primary or the
secondary is a Gemini model (backend source, `llm_model.py`, read Nov 2026; other pairs not recorded here, so
measure them). `max_retry_per_llm` 0, `retry_interval` 0.5 s, `retry_on_chunk_sent` false. Arjuna's prompt
cache is per call: nothing carries over from one call to the next, so the first turn of every call pays for
the whole prompt. The primary
is served through the platform's own LLM gateway; the fallback is an Azure OpenAI model through the Responses
API. The agent's model name in config (for example `callkaro/arjuna-2.5`) is not the name the object carries:
the object reports the gateway's internal model name.

Consequence seen on a real call: a primary that gives no answer within the timeout (6 s there) is abandoned for the fallback with
no retry, and the caller can hang up before the fallback answers. That call ended with zero LLM tokens and no
greeting, so a first-turn greeting that depends on the LLM is exposed to this. `update_llm` is what the
platform calls on every capability switch.

### Open questions (UNVERIFIED)

- Does `tts.update_options(...)` mid-call take effect, and does it survive the next
  `_maybe_update_tts_language`?
- Does editing the Soniox `language_hints` have any effect on an already-open stream?
- Does the language lock overwrite a manual change?

Test these on a throwaway version, one change per call, reading the object back after each.


## Field-verified behaviour (from call records and logs)

Observed on live agents, not read from platform code. Each item is a fact about what a call did.

### What reaches the in-call model

| Field | Reaches the model? |
|---|---|
| `systemprompt` and the five snippets (`model_response_snippet`, `language_switch_snippet`, `security_guardrails_snippet`, `function_calling_snippet`, `hold_call_snippet`) | Yes, together, every turn |
| A function's `description` | Yes, every turn, as part of the tool schema |
| A source_code function's Python signature and docstring | Yes. They are the tool schema; the model copies docstring examples closely |
| `parameters[]` on a source_code function | No. Dead config at runtime. Simulations still build the schema from it |
| `source_code` body | No, it runs server-side |
| `customPronunciations` | No. Applied at TTS time; stored agent turns keep the original text |
| `preFormatVariables` output | Yes, as the substituted value |

- In one agent, every logged call of a tool used the argument names from the signature; none used the different names listed in `parameters[]`.
- Put argument rules in the signature names and docstring, not in `parameters[]`.
- Treat every function `description` as prompt text. When a rule or language set changes, grep descriptions for it and sweep them for foreign script, which leaks into speech.
- `customPronunciations` appear to apply as plain substring replacement in key order. Assumed, not proven. Order keys longest first and leave out keys that are substrings of other words.

### In-call functions cannot read pre-call metadata

- In a Python `custom_in_call` function, `getattr(ctx, "call_metadata", {})` resolved to empty, including for keys a `custom_pre_call` with `update_call_data: true` wrote. The same keys were on the call record and post-call JavaScript read them as `context.call_metadata`.
- Whether the attribute is absent or present but empty is not established. The `getattr` default hides both, so the tool returns a plausible business rejection and nothing in the logs points at metadata.
- Never gate an in-call function on a metadata value. Pass the value as a typed parameter, return it from an earlier in-call tool, or render it into the prompt with a prompt-rewriting pre-call so the model can pass it.
- Before flipping a mock to live (`MOCK = False`), check whether the live HTTP payload reads metadata. That field goes out empty.
- Tell: one mocked in-call tool fails on one required field while every other mock succeeds.

### Pre-call order, cost and proof of execution

- Two `custom_pre_call` functions that both have `update_call_data: true` have no guaranteed order between them. Position in `functions[]` does not control it, and the platform may move a function to the end of the array on save.
- Never split a producer and its consumer into two pre-calls. Inline the producer at the top of the consumer's body. Add new derived logic inside the existing `update_call_data: true` function.
- Race tell: a field the consumer sets unconditionally is empty while its input is present, so the consumer ran first.
- When an agent needs new metadata keys and a rewritten prompt, merging stops at two pre-calls, one per protocol: only `update_call_data: true` may add keys; only `update_call_data: false` may rewrite the prompt, and it may only overwrite existing keys.
- Every pre-call adds to time-to-first-ring on every call, even when its body exits at once. The cost shows as ring delay, not in `avg_llm_ttft`.
- Pre-calls never appear in `functions_called`, which lists in-call and post-call functions only.
- Proof a pre-call ran: compare the record's `call_metadata` with the version's declared placeholders. Keys matching declared placeholders are input and prove nothing; only a key the function itself invents proves it ran. Name diagnostic keys without a leading underscore, because the cleanup function deletes every `_` key before the record is saved. A missing invented key means the code never reached that line.
- A pre-call that raises stops the dial: the call is not placed and is saved with `hangup_reason: PRE_CALL_FN_FAILED` at 0 seconds. A deliberate gate and a signature or flag mismatch look the same. Read the function source for `raise` and the call metadata for the function's own reason keys: present means the code ran and chose to stop, absent means it never ran. Only a raise stops the dial; a failure value written to metadata still places the call.

### Call direction and leg numbers in `call_data`

No doc lists the keys of `call_data`; only `call_data.get("name")` appears in a reference example. Observed values:

| Call type | `direction` | `name` |
|---|---|---|
| Inbound | `inbound` | `inbound` |
| Outbound via `cku calls make --test` | `outbound` | `outbound-test` |
| Outbound from the dashboard test form | `outbound` | `agent-test` |

- `name` is certainly in `call_data`; `direction` is on the call document and probably in `call_data`. Read both.
- The call document uses `from` and `to`. A `from_number` / `to_number` convention did not fire on one account. Read both pairs.
- A dashboard `agent-test` leg has the account's own number in `from` and an empty `to`. On an inbound leg, `to` is the account's number. Inbound calls arrive with no campaign metadata.
- Gate on exact membership: lowercase both keys and test `"inbound" in (direction, name)`. Fail safe to "not inbound" when neither is present. Treating `agent-test` as inbound writes the account's own number as the customer's.
- Resolve the customer's number by elimination: collect every leg number, drop any that matches the account's numbers (`cku numbers list`), keep what remains, accept only a full 10 digits, never blank an existing value.

### Which version and config a call ran

- `publishedVersionsByLanguage` can hold a different published version per language. A call that resolves to a language up front runs that version. A call that starts in one language and switches implicitly mid-call stays on its starting version (when `switchableLanguages` is empty). An edit to one version reaches only calls that resolve to it.
- `advancedAbTestRules` evaluate the dial payload. A field filled in later, even if visible in the CSV export, does not count. A lead that matches no rule falls to `publishedVersionsByLanguage` for the language the CRM stamped on it. A `returnType: version` rule that fires on about half the leads means its key is missing from the dial payload.
- The published pointer can stay on one version while that version's config is edited in place, and version history does not show it. Every call record carries `configuration` (LLM model, temperature, transcriber, voice) as used at call time. To date an in-place edit, sample one call per day and diff `configuration`.
- Before patching, read `publishedVersionsByLanguage`, not only `publishedVersionId`, and say which languages the patch does not cover.

### The language switch tool hands the call to another version

- When `switchableLanguages` is populated, the runtime tool `switch_agent_language({"language_code": "hi"})` does more than change output language: the call continues on the version published for that language.
- `when_to_transfer` is not a gate. It fired on turn one against a plain English reply despite a four-word rule written there.
- After a transfer the whole call record is attributed to the destination version, so its connect and conversion rates include already-engaged calls. In one 30-day comparison, 83.7% of a version's records were transfer legs and it looked like 93% connect against 40-50% for cold outbound.
- `post_call_user_req_lang_change` under-reported transfers by about 38 times (84 flagged of 3,215). Find transfer legs by grepping transcripts for the transfer line, or suspect them when a version connects above about 80%.
- Leave `switchableLanguages` empty on an agent that handles all its languages in one version. Implicit switching then comes from `language_switching: true`, the prompt and `language_switch_snippet`, and nothing hands the call away. Populate it only when a separate version is published per language.
- Symptoms of an unintended hand-off: the agent speaks lines the tested version does not have, or `functions_called` shows a function the version lacks. In a simulation, `switch_agent_language` in `functions_called` confirms the field is live.
- An export may not serialise `switchableLanguages` (`switchableAgents` probably the same), so a write-then-export check can report a persisted field as missing. Confirm behaviourally.

### `end_call_msg` is a substring match

- An entry matches as a substring of the agent's spoken turn. A prefix before it and punctuation after it still fire. Any other wording difference never fires: no fuzzy match, no language metadata on entries. A trailing danda or full stop not in the entry did not matter.
- A short entry (`bye`) fires wherever it appears in any agent turn.
- `ended_by: end_call_msg_match` on a record proves the matcher fired; `max_turns` means it never did. `ended_by` does not say which entry or language matched.
- `hangup_reason: PARTICIPANT_REMOVED`, with the record closing about 2 seconds before TTS finishes, is the normal auto-disconnect signature, not a bug.
- Write closing rules as "end the turn with this exact sentence". A short acknowledgement before it is safe, so a one-turn confirm-and-close works. Never let the model paraphrase the sentence.
- When a reviewer supplies a closing line, compare it with `end_call_msg` character for character and swap near-misses for the listed phrase. After any prompt rewrite, assert every `end_call_msg` string still occurs in the prompt.
- Medium confidence, 14 closings: when the persona may add a word inside a closing (a vocative), list the closing's final clause, not the whole line. Back-test: every real final turn should match, no mid-call agent turn should match, and each entry should occur in the prompt only inside closings. A closing with variable text cannot be a full-line entry; its fixed final clause can.
- Medium confidence, inferred from a log timeline: an `end` function called in the same response as the closing line decides the end before the closing is heard. Playout finishing early on any caller sound then cut the closing and the call, and the model copied the function name into the spoken text in about 1 of 10 closings. A prompt rule cannot remove either fault.

### Post-call functions

- `context.functions_called` is per-call and immutable. Read in-call results from it, never from `_` metadata, which cleanup removes in no guaranteed order.
- Do not add a protected-keys allowlist to the cleanup function. It pollutes the CRM payload the cleanup exists to sanitise, and a re-dial can inherit a stale internal flag and report a wrong price.
- Do not treat a value that every in-call invocation rewrites, recovery and error paths included, as a record of what was offered.
- A post-call function can write `context.post_call.<key>` without that key being in the version's `postcall` array. CRM-bound keys written by a function need no declaration.

## Probe recipe (to re-measure or go deeper)

A clone made with `--language` may take that language's published slot (observed once on an older official CLI build, not checked on `cku`). Read `publishedVersionId` right after cloning.

1. Clone a version: `ck agents clone-version <agent> --versions <src> --name "<probe name>" --prompt-type 2
   --language hi`. Never probe on a live or published version.
2. Add two functions with `ck agents update <agent> --versions <new> --set @file.json` (only `functions` and
   `capabilities`): a `custom_pre_call` that logs and returns `system_prompt` unchanged, and a `custom_in_call`
   taking `ctx` that logs and returns a dict.
3. Add one sentence to the first capability prompt telling the model to call the in-call probe once, silently,
   before speaking.
4. Filter every logged value. Drop the whole value when the name looks secret (key, secret, token, password,
   auth, cookie, credential). Masking only part of a secret leaves its tail in a stored log.
5. Dial with `cku calls make --agent <a> --to <n> --metadata "$(cat compact.json)" --versions <new> --test`
   (git-bash; metadata must be one-line JSON). Test calls need the owner's go-ahead each time.
6. Read the log and write the results to a file (terminal output can be swallowed). Check that the probe's
   start and end marker lines are both present before concluding anything: a call can fail before the probe
   runs, for example when the primary LLM times out and the caller hangs up before the model's first turn.

Not yet probed: `inspect.signature` and docstrings for the global helper table; the contents of
`utils.webhook_utils`, `utils.whatsapp_utils` and `utils.database`; what `x_secrets` is (dict, object or lazy
loader), keys only; whether `print` goes anywhere.
