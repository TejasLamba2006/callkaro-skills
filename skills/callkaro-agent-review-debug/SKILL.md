---
name: callkaro-agent-review-debug
description: Review a CallKaro voice agent or find the root cause of a bad call. Use when auditing an agent version or prompt, scoring it, hunting contradictions and duplication, or when a call went wrong and someone wants to add a rule. Covers the 7-layer review order, the most common findings, and a root-cause debug method (evidence, frequency, layer, existing text, smallest fix, verify) that forbids patching with another NEVER line.
---

# Reviewing and Debugging an Agent

Two jobs, one discipline: find the cause before touching the prompt. The failure to avoid: someone pastes an issue into an LLM, it appends another rule, the rule ships, and nobody knows why the issue happened or whether it is fixed. Each patch adds duplication and contradiction until the prompt cannot be maintained.

Reference files: `REFERENCE-failure-modes.md` (known causes by symptom, fix for each), `REFERENCE-rca-protocol.md` (deep RCA steps, minimal-change ladder, report template), `REFERENCE-health-index.md` (0 to 100 design-first score).

Companions: `callkaro-agent-design` (what a good design looks like), `callkaro-conversational-agents` (prompt body), `callkaro-functions`, `callkaro-post-call`, `callkaro-qa-framework` (scored review plus simulations), `callkaro-qa-grader` (grading tester calls), `callkaro-cli` (commands).

## Review order

Each layer depends on the one before it.

1. **Design.** Read the SOW first. Does the architecture fit the flow? Are stages real stages (at least 2 agent turns or 3 user turns)? Boundaries and transition conditions defined? Do capabilities or nodes together cover every branch? Is everything knowable before the call handled by pre-call functions, not prompt logic?
2. **Prompt structure and content.** Numbered, titled sections in order. Base vs capability content in the right place. No duplication, contradiction, leftover text, emoji or exaggeration. Instructions clear and short. SAY lines at decision points, GOAL blocks short, "how to use this prompt" present where required. Universal objections covered. Endings correct. Metadata placement right for latency (per-call data last).
3. **Functions.** Right type and scope for each. P0 loads data; other pre-calls replace the placeholders they own and none stays raw. In-call functions few and justified, gates in `function_calling_snippet`. Post-call functions follow the concurrency and logging rules. No function mentioned by the prompt is missing from the active scope.
4. **Post-call variables and metadata.** Every metadata field the flow needs is used; every output the SOW asks for exists; descriptions self-contained and English; dispositions and `conversion_reason` match the SOW; exact values come from functions.
5. **Data flow.** Trace one call end to end: metadata in, P0, each pre-call, each placeholder, in-call updates, post-call overrides, cleanup, webhook. Nothing read before it is written; nothing written twice by different owners.
6. **Configuration against the SOW**: opening, endings and `end_call_msg`, silence (strategy `basic`/`advanced`; with `advanced`, every spoken `custom` step has a message in each language and a closing last step is also in `end_call_msg`), gender detection timing (`gender_detection_delay` + `gender_detection_min_audio` shorter than a typical call, or detection is pointless), `secondary_model` set from another provider (required for Bedrock, realtime and fine-tuned primaries, which automatic failover skips), KB `per_kb.when_to_use` specific per KB, voicemail, time limit, background noise, language settings (`language_switch_min_words` equals the prompt rule), pronunciations, pre-formatting, `punctuations_to_remove` (default token list plus every in-call function name; see `callkaro-voice-agents`).
7. **Model-size flag**: an expensive, large model on a very small capability or prompt.

Out of scope for review: LLM, STT and TTS selection (except flag 7) and hardcoded API keys in older functions.

Inspect completely before scoring: full prompt text, full capability prompts, function source. Previews are for discovery only. `cku agents get <id>` and `cku agents export` give the full version; `cku agents versions <id>` lists versions.

Score each check 0 to 10 with what is good, what is bad, the smallest fix and a precise reference (section, capability, function, field). Scoring bands and workbook: `callkaro-qa-framework`.

Output format when not producing the workbook:

| Area | Check | Score | Good | Bad | Fix | Reference |
|---|---|---|---|---|---|---|

## Most common findings

- Contradictions between base prompt and a capability, or between two capabilities.
- The same instruction written three times in different words.
- Prompt if/else logic a pre-call function should resolve.
- Persona-wide rules repeated inside capabilities, or stage flow inside the base.
- One-line capabilities that cause ping-pong switching.
- Placeholders no function replaces, or a function replacing a placeholder that no longer exists.
- Post-call descriptions referring to prompt-only terms the analysis cannot see.
- A terminal branch with no closing line.
- Save-blockers AI-FDE now enforces and the CLI does not: an unreachable pathway stage, a spoken placeholder (`[PLACEHOLDER]`, `[CUSTOMER_NAME]`), a code function with neither code nor API, an invalid function name, two end-call functions. Check these by hand before any push.
- A wait node reached from an LLM transition, or longer than ~5 s with no message around it.
- `cku agents update` without a `--commit` message that says why.

Newer settings and how each should be set: `callkaro-voice-agents/REFERENCE-settings-playbook.md`.

## Debugging: root cause, never a patch

1. **Evidence.** Get real call ids. Read the transcript (`cku calls get <id>`) and the raw log (`cku calls logs <id> "grep -E ' - (ERROR|WARNING) - ' /call.log"`). Note the exact turn where behaviour went wrong and which capability or node was active. Check `chat_history[].metrics.llm_metadata.model_name` first: a `FallbackAdapter` turn means the platform's degraded model ran, so behavioural faults in it are infrastructure, not prompt. To see whether a tool was called, look in `chat_history` for items of type `function_call` (and their outputs): they have **no `role`**, so a filter on `role` or on a `tool_calls` field finds nothing and wrongly reads as "the model never called it". Cross-check with `functions_called`, which the platform fills for every in-call result. The platform's own filler ("अच्छा", "um", "uh" after 2 s of bot silence) also appears in `chat_history`; it is not something the prompt produced.
2. **Frequency.** How often? Look across calls (`cku calls list`, post-call flags) and reproduce in simulation (several runs, `cku sim run ... --epoch 5 --wait`). A one-off and a 40 percent failure are different problems.
3. **Root-cause layer.**

| Layer | Typical symptoms |
|---|---|
| Data / metadata | wrong or missing value spoken, placeholder spoken aloud, wrong branch from the start |
| Design | agent stuck or bouncing between capabilities, branch with no home, switch at the wrong moment |
| Prompt | contradictory behaviour across calls, a rule ignored because another overrides it, ambiguous instruction |
| Function | wrong result, error, timeout, repeated side effects, agent claims an action that did not happen |
| Configuration | call does not end (closing line not in `end_call_msg`), wrong language, silence handling, transcription or voice issues, voice reads out a token or function name (`end_call`, `<Wait>`) because it is missing from `punctuations_to_remove` |
| Model / serving | agent speaks `call:name{...}`, special-token markers (`<...>`) or its own planning; a decided function never reaches `functions_called`; a sentence loops right after chained tool calls. Not a prompt bug: no NEVER line, escalate with call id and turn (see `callkaro-voice-agents/REFERENCE-arjuna-3.5-beta.md`) |

Interruption and silence-STT checks (config and voice layer):

- Agent cuts itself off, or ignores barge-in, in one phase only: check `capabilities[i].vad_configuration.manual_interruption_duration` (**Capability VAD Overrides** / **Node VAD Overrides**, 0.3–5s) on the active capability or node first, then version-level `vad_configuration`. Version-wide tuning alone will not explain a single-phase fault.
- Agent pauses or cuts off on acknowledgements: inspect the saved `vad_configuration.non_interruptible_words` and full STT transcript before changing the prompt. Distinguish temporary pause/resume from confirmed interruption. Check `interrupt_min_words` for real interruptions and `clear_buffer_if_not_interrupted` when a turn seems lost. See `callkaro-voice-agents/REFERENCE-non-interruptible-words.md`.
- Caller heard only after two "hello?" silence prompts: the runtime switches from the primary `transcriber` to `secondary_transcriber` after the 2nd silence message fires. If speech starts transcribing only after silence #2, the primary transcriber failed to pick up the caller's audio and `secondary_transcriber` took over. Check the call log for the transcriber switch and verify every agent has `secondary_transcriber` set to a different provider with matching language.

4. **Check existing text first.** Search the prompt and snippets for anything that already covers or contradicts the behaviour. Most "missing rules" are present but overridden elsewhere. Quote what you find.
5. **Fix at the root, smallest change.** Prefer, in order: fix data or a pre-call function; fix design; remove or merge conflicting text; fix the function; add a rule only when one is genuinely missing. For a rule the agent keeps missing, deliberate double placement in prompt and snippet is allowed; contradictions between the two never are.
6. **Verify.** Apply in a NEW version (`cku agents clone-version`, then `cku agents update --versions <new>`). Rerun the failing case 5 times plus related regression cases; compare with the old version.
7. **Report**: symptom, evidence, frequency, root cause, fix, verification result.

### Do not

- Add a rule because one call misbehaved.
- Fix without reading the transcript and the log.
- Declare it fixed without rerunning the case.
- Edit a live version in place.

## Using an LLM for this well

An assistant with the CLI amplifies whatever method you give it. Ask it for the root cause with evidence and frequency, to check existing prompt text for conflicts, and to show the smallest fix; then verify with simulations. Never ship a suggested patch without that loop.
