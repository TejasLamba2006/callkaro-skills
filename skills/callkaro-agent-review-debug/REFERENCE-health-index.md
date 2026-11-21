# Agent Health Index (0 to 100)

A design-first score of how well an agent version is built. It judges what can be read from the version itself (prompts, functions, post-call configuration, settings) against the house method in these skills. Live results (conversion, connect rate) are recorded beside the score but never change it. Recording both lets you check over time whether higher scores track better outcomes.

This is the compact roll-up of the review order in `SKILL.md`. For 0 to 10 scoring per check with a workbook, use `callkaro-qa-framework`.

## Scoring a sub-point

- **2** meets the bar, **1** partly there, **0** missing or broken, **N/A** cannot apply to this agent (for example pathway checks on a single-prompt agent).
- Every score below 2 cites evidence: the section, capability, node, function or field, and a short quote.
- Score what is in the version, not what the prompt claims. A "never re-ask" rule the flow contradicts scores 0.
- Inputs: the full version (`cku agents get <id> --versions <v> --json`), the SOW or call-flow document if one exists (without it, judge against the agent's evident purpose and say so). Previews are not enough; read full prompts, capability prompts and function source.
- The scorer should not be the session that built or changed the version.

## Roll-up

1. Point score = sum of its sub-point scores / (2 x applicable sub-points).
2. Section score = average of its applicable point scores x section weight.
3. Index = sum of section scores. If a whole section is N/A, rescale the remaining weights to 100.
4. Round to one decimal and report the band.

| Index | Band | Meaning |
|---|---|---|
| 85 to 100 | Exemplary | Worth learning from; note which patterns earned full marks |
| 70 to 84 | Healthy | Sound; fix the low points when the agent is next touched |
| 50 to 69 | Needs work | Likely to show in calls; plan fixes |
| below 50 | At risk | Design problems; review before more traffic |

Record per scoring: date, version id, rubric version, index, the five section scores, band, scorer, plus a KPI snapshot (date range, calls analysed, connect rate, average duration, share under 30 seconds, conversion rate, any client KPI; `n/a` with no live traffic). The snapshot is recorded, never scored. Version the rubric: any change to checks or weights bumps its version, and each record names the version used.

## 1. Design and architecture (weight 30)

**1.1 Architecture fit**
- Type matches the flow: a short flow with few branches is a single prompt; a long or branched flow uses capabilities or a pathway.
- Switching is as deterministic as it can be: switch points expressible as conditions are transitions, not prose; multi-prompt exits are exact.
- Model sized to each stage: no large model on a tiny stage.

**1.2 Stages and boundaries**
- One stage per capability or node, each holding at least 2 agent turns or 3 user turns; no one-line ping-pong stages.
- Every boundary has a stated entry and exit condition; no routing prose inside pathway nodes.
- Persona-wide rules only in the base; stage flow only in stages.

**1.3 Branch coverage**
- Every branch has a home and an exit: busy, wrong person, proxy, not interested, agrees, objects, function fails, already done.
- Every universal objection that can occur in this use case is handled.
- Every ending is listed and finishes with a configured closing line.

**1.4 Precompute and data flow**
- Everything decidable from metadata is decided in a pre-call function, not prompt if/else.
- Each placeholder has one owner and a fallback; nothing can be spoken raw or empty.
- Nothing is read before it is written; one writer per value from the first pre-call to the webhook.

**1.5 Function economy**
- In-call functions only for live data, conversation-dependent calculation or unmissable actions.
- Prices, approvals and ids are written by functions, not extracted after the call.

## 2. Prompt craft (weight 25)

**2.1 Structure**
- Every section numbered and titled; every rule has an address.
- A how-to-use section for semi-scripted and open-script agents.
- Static content first, per-call metadata last, when latency or cost matters.

**2.2 Clarity and economy**
- Each rule once (deliberate double placement excepted).
- Base, stages, snippets and function descriptions agree.
- Literal instructions; no leftover text from old versions; no emoji or shouting.
- No padding; GOAL, MUST CONTAIN and NEVER blocks short.

**2.3 Conversation control**
- Lines that decide the flow or carry commercial, legal or system weight are SAY lines.
- One question per turn; wait markers; acknowledgements are not taken as answers.
- Carry, never re-ask, anti-repetition, classify the turn.
- After an objection the call resumes at the same step, count and value.

**2.4 Language and speech**
- Operational text in English; caller lines in native script and spoken register.
- One persona gender, declared once, consistent in every line, matched by the voice.
- Numbers, dates, phone numbers and missing values handled for speech.

**2.5 Snippets and guardrails**
- Model-response, function-calling and security snippets fit the agent and never contradict the prompt.
- The agent claims an action only after the function result says it happened.
- The prompt describes failures instead of quoting wrong example lines.

## 3. Functions (weight 15)

**3.1 Contracts**
- `update_call_data` matches the signature; the function type fits the job.
- Each function sits where it is needed; nothing the prompt names is missing from the active scope.
- In-call descriptions state when to call and what must be true first.

**3.2 Robustness**
- HTTP timeouts, missing-data handling and safe defaults; the prompt never breaks.
- Revalidates before acting; a repeated call is a no-op, not a second booking.
- Compact, speech-ready returns; refusal wording comes from the tool's output.

**3.3 Post-call hygiene**
- One writer per field; exactly one `functions_called` entry per post-call function.
- `_` keys cleaned up; consumers read `functions_called`, not deleted metadata.
- New code reads credentials from the secrets mechanism, never hardcoded.

## 4. Post-call and outcomes (weight 15)

**4.1 Coverage**
- Every output the SOW needs exists with the right type.
- Coded reasons paired with verbatim fields; DND, wrong-number and callback flags where relevant.

**4.2 Extraction quality**
- No description depends on a term only the prompt defines.
- The analysis prompt says to extract only what the transcript supports.

**4.3 Outcome logic**
- `conversion_reason` is a true/false checklist tied to function evidence.
- Duration buckets set deliberately; real calls are actually analysed (see the disabled-analysis entry in `REFERENCE-failure-modes.md`).

## 5. Configuration (weight 15)

**5.1 Opening and ending**
- `speakfirst` matches the prompt; the greeting is never spoken twice.
- `end_call_msg` holds every closing line in every language, and only genuine final lines.

**5.2 Language and speech stack**
- Transcriber languages equal the version's languages.
- `language_switch_min_words` and allowed languages equal the prompt rule.
- Voice gender matches the persona; pronunciations and pre-formatting cover names, numbers and brands.

**5.3 Call behaviour**
- Silence handling and its language fit the conversation.
- Voicemail, time limit, hold and transfer set as the SOW needs.

## After scoring

List the top three fixes by impact, each as a ladder rung (`REFERENCE-rca-protocol.md`). When the index is 85 or more, every point at full marks is a pattern worth noting with its exact location and why it works.
