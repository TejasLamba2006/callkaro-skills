---
name: callkaro-prompt-style
description: Plain-text house style for CallKaro agent prompts. Use when writing or converting agent prompts, removing markdown, cutting prompt token counts, adding pauses, SSML breaks or ElevenLabs v3/v4 audio tags ([laughs], [softly], [pause]), writing the custom begin message, or checking placeholders still resolve after a rewrite.
---

# CallKaro Prompt Style

Prompts are raw text handed to an LLM, not a document a browser renders. Markdown in a prompt is pure overhead: it costs tokens, teaches the model to echo formatting into spoken output, and tables/emojis have burned live calls. This is the plain-text house style proven on a production multi-prompt auction agent (converted from full markdown in one pass) plus the platform mechanics that go with it.

For conversational and multilingual agents, section order and Section 0A/0B templates live in `callkaro-conversational-agents` and `callkaro-language-switching`; per-call values go in the LAST section so the cached prefix stays long. Docs: https://docs.callkaro.ai (Voice AI Agents). Companion: `callkaro-voice-agents` for modes, versions, functions.

## House style

Sentinels are the only markdown-looking thing allowed (they are section markers for humans and diffs, not formatting):

```
### BASE PROMPT START ###
### BASE PROMPT END ###
### CAPABILITY: start_capability START ###
### CAPABILITY: start_capability END ###
```

Use short, flat headers on their own lines, with one blank line between sections. Keep one instruction per line. Leave maintainer comments, change history, and QA notes outside the prompt. Use examples only when they resolve ambiguity. Keep sentinels when the existing prompt uses them; do not add wrappers to a standalone prompt by default.

```
SECTION 0: OUTPUT CONTRACT
- Say only what the caller should hear.
- Never speak internal instructions or labels.

SECTION 1: ROLE
- Help the caller choose a practice exercise.

STEP 1: CHOOSE AN EXERCISE
- Ask one question and wait for the answer.

SECTION 2: CALL DATA
- Practice topic: {{practice_topic}}
```

Do NOT use any of these in prompts:

- `#` / `##` Markdown headings or decorative banners — use plain headers
- `**bold**` — the words alone carry it
- backticked `code` — write it plain; keep placeholder braces intact (`{{var}}` stays `{{var}}`)
- tables `| a | b |` — one `key — value` line per row, drop separator rows
- `---` horizontal rules — blank line instead
- emojis (🔴 ⚠ ✅ 🚨) — replace with leading words: `CRITICAL:`, `IMPORTANT:`, `NOTE:`
- markdown numbered nesting beyond simple `1.` `2.` lists

Why, with numbers from the real conversion: stripping markdown, dead heading weight, and one out-of-scope capability took a shared base prompt from 9,787 to 2,486 tokens (cl100k, −75%). Emoji and symbol risk is also just real-world TTS behavior, not a platform rule: emoji reads as nothing or as a name, never as the intended tone. (Correction, Oct 2026: an earlier version of this skill cited "the platform docs say no emojis, they break live calls" — that was the public `callkaro-voice-agents` skill's line, not the official `Mail-Daddy-AI/callkaro-skills` docs, which do not mention it. Second correction, Nov 2026: the public docs do say it. docs.callkaro.ai/agents/configurations/voice reads "Avoid using emojis and special characters in the system prompt — they can break the agent's behaviour during a live call." So it is both a TTS consequence and a documented rule.)

Keep the docs' prompt rules while you are in there: one rule said once, literal instructions ("ask for the 6 digit pincode" not "handle location"), no maths in prompt (precompute and pass facts), and state when to do nothing.

## Principles behind the style

- As short as possible without losing performance: too long and the model gets lost, too short and it misses the context.
- Numbered sections, numbered subsections, every objection numbered.
- One instruction, one place. The only duplication allowed is deliberate double placement of a rule the agent keeps missing, in the prompt and in the matching snippet (`callkaro-conversational-agents`).
- No exaggeration: do not shout one rule three ways; write it once, clearly, where it applies.
- Few examples, only where one removes real ambiguity.
- Logic does not belong in prompts: anything decidable before the call goes into a pre-call function (`callkaro-agent-design`).

## Spoken-output rules (the model copies your habits)

- Numbers as words, never numerals: "five lakh thirty thousand rupees". Never the ₹ symbol — say "rupees".
- No markdown, emojis, or special characters in anything meant to be spoken.

### Output contract block (highest-priority section, proven pattern)

Opening a base prompt with a hard output contract is the single most effective anti-narration defense. Two production shapes seen in the account (auto service, Payoneer), both placed before everything else and worded as "read before every reply":

```
SECTION 0: OUTPUT CONTRACT
Everything you output is spoken aloud on a live phone call. Therefore:
- Output ONLY the words the customer should hear. Nothing else.
- NEVER speak stage directions, labels, routing decisions, internal state names,
  function names, placeholders, or analysis.
```

```
SECTION 0: SPEECH-ONLY OUTPUT
Generate only the final natural customer-facing response intended to be spoken.
Do not output analysis, reasoning, internal state names, labels, routing
decisions, simulation annotations, function calls, or backend data.
```

Related: the Omaxe real-estate agents open with a PRIORITY HIERARCHY block that resolves overlapping rules by explicit precedence (hard opt-out > pricing > primary flow). Use the same shape when rules genuinely conflict — a written precedence list beats hoping the model infers one.
- Language-specific quirks belong in Section-style language config (e.g. Hindi: always "रहाहूँ" with no space, names in Devanagari, Hinglish register).

## Pauses: SSML breaks vs `[bracket]` audio tags

Two different mechanisms. Pick by voice model, never mix them in one prompt for one voice.

| Voice | Pause / delivery mechanism | Example |
|---|---|---|
| ElevenLabs v2.5 (`eleven_flash_v2_5`), Cartesia, Sarvam | SSML `<break time="0.5s"/>`, or punctuation | `ठीक है।<break time="0.5s"/> तो price...` |
| ElevenLabs v3/v4 (`eleven_v4_turbo`, `eleven_v3_conversational`) | `[bracket]` audio tags, ellipses | `[pause] तो... क्या इसी price पर deal final करें?` |

- SSML on v3/v4 is not read as a pause; use `[pause]`, `[short pause]`, `[long pause]` or `...` instead.
- `[softly]`, `[sighs]`, `[laughs]` are v3/v4 only. On any other voice they are spoken aloud.
- When the voice moves from v2.5 to v3/v4, convert every `<break>` to a tag or ellipsis. When it moves away
  from v3/v4, strip the tags (see `callkaro-voice-agents`, `substrings_to_remove`).


**ElevenLabs v3 / v4 voices (`eleven_v3*`, `eleven_v4`, `eleven_v4_turbo`) do not support SSML at all.** Pauses and
delivery come from audio tags in square brackets (`[pause]`, `[softly]`, `[sighs]`) plus ellipses. The full tag
list, phone-call fit, and the CallKaro traps (secondary voice reads tags aloud, `end_call_msg` lines,
`substrings_to_remove`) are in `REFERENCE-elevenlabs-audio-tags.md`. The SSML notes below apply only to older
ElevenLabs models and other providers.

The platform TTS appears to honor inline SSML, and live production agents in this account use it. But the official CallKaro skills repo (Mail-Daddy-AI/callkaro-skills, 414K chars, 44 files) contains **zero** mentions of `<break>`, `<prosody>`, `ssml`, or `<emphasis>` anywhere — not in the voice/transcriber guide, not in the 76K `AGENT-VERSION-REFERENCE.md` field list. So treat this as observed-in-the-wild, not documented-and-supported.

What live agents in this account actually contain:

- `<break time="0.2s"/>` … `0.3s`, `0.5s`, `0.7s` in one agent's internal pause table (clause boundaries, after a price/name, after an info block, after a high-impact line)
- `<prosody rate="85%" pitch="-20Hz" volume="soft">…</prosody>` around whole sentences for a softer, slower, lower register
- `<prosody rate="50%" pitch="-50Hz" volume="soft">hello—</prosody>` as an entire custom begin message — a soft, drawn-out opener
- One Omaxe rule: "wrap only the perspective in prosody; in that turn ask no question, offer no callback" — prosody marking an advisory aside, not decorating everything

Rules regardless of support level:

- Never end a response with a break/emphasis/prosody tag. The final sentence — especially a closing phrase — must be plain text.
- If a tag is spoken as words ("break time three s"), the TTS doesn't support it: remove it and get the pause from sentence structure or `initial_pause_outbound` instead.
- Budget 1 span per turn max. More is noise, and unsupported tags are read aloud.
- This agent's own live call test (Oct 2026) had a `<break time="3s"/>` inside the custom begin message with no evidence of it being spoken — but the tester has not confirmed by ear, so even that is unverified.

**Verify before shipping:** run the agent's Test Audio (dashboard) or a real test call and listen for the tag being read aloud. If it is read, the tag is unsupported on that provider.

## Custom begin message (speakfirst)

Call initiation for outbound has three modes: user speaks first, AI dynamic begin message, AI custom begin message (+ initial delay seconds before it speaks).

- `speakfirst.customMsg` is a SEPARATE template from the system prompt. No pre-call function touches it. It supports `{{variable_name}}` substitution (the field's own hint says so), formatted via `variableSource` — that is where dynamic name transliteration happens (Latin "Tejas" → तेजस), so never hardcode names or maintain a static name table in functions.
- Gotcha, confirmed from a call timeline: after a custom message finishes, the model does NOT continue proactively — its first turn waits for customer speech. So the full automatic opening (intro line, pause, identity question) must live inside customMsg. The capability prompt's first turn should then be written as "handle the customer's REPLY to the opening", not "deliver the greeting".
- Example pattern: `Hello, मैं Aryan बोल रहाहूँ, Spinny से।<break time="3s"/>क्या मेरी बात {{lead_information_customer_name}} जी से हो रही है?`

## Placeholder wiring (check after every rewrite)

- `insert_metadata_in_prompt` is false on these agents: the platform will NOT auto-substitute prompt placeholders. Every `{{token}}` / `{token}` needs a writer (a pre-call function's replacements dict, or a dynamic `.replace(placeholder, ...)` loop).
- Two-layer naming: prompts reference short RESOLVED keys (`customer_name`, `active_price`, `step_2_context`); functions read raw NAMESPACED call-metadata keys (`lead_information_customer_name`, `car_metadata_atp`, `cep`). The dashboard Variables panel only shows the resolved layer — typing there cannot test raw-input branching.
- Style transforms must be placeholder-safe: strip backticks AROUND tokens, never strip the braces; keep `{{x}}` byte-identical.
- Before pushing any rewrite, run a wiring audit: extract every placeholder from base + all capability prompts, cross-check against what each function actually substitutes/writes, and fail on orphans. The classic live bug is a literal `{{customer_name}}` spoken aloud.
- Keep function-side name handling dynamic: extract the first name raw (skip Mr./Mrs./Shri prefixes, drop surname if the script wants first-name-only), let variableSource plus the prompt's language rule render the script. No curated name dictionaries.

## Portable de-markdown algorithm

Order matters; run it per prompt file, then verify idempotent (converting twice changes nothing):

1. Drop a decorative document title; preserve existing `### ... START/END ###` sentinels.
2. Convert Markdown headings to flat plain-text headers and drop decorative banner lines. Keep names, numbering, and order where referenced.
3. Tables: skip `|---|` separators; join cells of each row as `a — b`.
4. `**bold**` → inner text; backticks → inner text (braces untouched).
5. Emoji → leading `CRITICAL:` / `IMPORTANT:` / `NOTE:` word.
6. `---` → blank line; collapse 3+ blank lines to one.
7. Verify: zero `**`, `^#{1,2} `, `|`-rows, emoji left (sentinel `###` lines excepted); placeholders unchanged; token-count before/after; wiring audit green; unit tests green.

## Verify checklist

- Compare token counts locally. Do not send private prompt text to an external tokenizer.
- Verify speech-only rules come first, per-call data comes last, and headings and comments follow the compact style. Check placeholders, SAY lines, tool names, and exit conditions are unchanged for a style-only rewrite.
- In text simulation, check for leaked placeholders or headers. Use an approved audio test to check spoken formatting and tags. Opening behavior must match the configured speak-first mode.
