---
name: callkaro-language-packs
description: Per-language writing packs and the localization method for CallKaro voice agents. Use when localizing or re-authoring an agent into an Indian language, writing caller-facing lines in Hindi, Hinglish, Tamil, Telugu, Kannada, Malayalam, Marathi, Bengali or Gujarati, checking a pack before localization, fixing bookish or translated-sounding lines, deciding number, date, height or money phrasing, honorifics and how to address the caller, words the transcriber mishears, yes-word and relation-word lists, closing lines per language, or checking language parity between sibling versions. Holds PACKS.md (one section per language, tagged native-confirmed or suggested) and TEMPLATE-pack.md.
---

# Language Packs: Re-author, Never Translate

Caller-facing lines in an Indian language must be written the way a native city speaker or a customer-care agent from that city says them on a phone call. Translating a working Hindi or English line gives a bookish line, and sometimes a wrong one. This skill holds the method and the per-language packs.

Companions: `callkaro-language-switching` (Section 0A, config that must agree), `callkaro-conversational-agents` ("Writing each language": spoken verb endings, loan-word table), `callkaro-conversational-voice` (why turns sound human), `callkaro-voice-agents` (field reference), `callkaro-cli` (`cku`).

## The principle

For every caller-facing line capture first:

- content and context: what the line must achieve at this point of the call;
- tone: respectful, warm, brisk, reassuring;
- vocabulary, sentence build and how much English is mixed in;
- who speaks: persona, seniority, familiarity.

Then write the line fresh in the target language, spoken register, not literary and not textbook. Name the regional variety (Chennai urban Tamil, the Telugu of the campaign's region) and ask when unclear. Look up the pack before writing; a pack entry beats your own guess.

Operational text stays English: role, goal, headings, steps, conditions, function guidance, guardrails, post-call descriptions. Only lines the caller hears are in the target language and script.

## Two operations

| Request | Operation |
|---|---|
| "Create a Tamil version" | New version. Clone the base version into the target language, then re-author its language layer. Cloning translates nothing. |
| "Add Tamil to this agent" | Same version, implicit switching. Add the language beside the existing ones; existing language content stays untouched. |

If a request could mean either, ask once.

## What changes, what stays

Changes (language layer only):

- caller-facing dialogue: SAY rows, scripted lines, rebuttal speech, opening `customMsg`, `end_call_msg` lines, silence prompts, voicemail line, `msg_while_executing`, `msg_while_switching`, caller-facing strings inside function code;
- the glossary, vocabulary and sentence-style instructions in the prompt, and the language section;
- transcriber and voice config, `default_language`, `silence_language`, `customPronunciations`, `preFormatVariables` where script matters;
- for implicit switching: `language_switching`, `language_switch_min_words` (equal to the prompt rule), `allowed_languages`.

Stays identical, character for character: every operational instruction, flow, logic, conditions, function names and parameters, variable names and placeholders, post-call field names, types and descriptions, models, webhooks.

Persona: a new-language version gets a native name suited to the language and use case, same gender. A language added inside an existing version keeps the persona name. Declare `Persona gender: male|female` once in English in Role, keep every self-referencing verb consistent, pick a same-gender voice.

## Process

1. Ask which sibling version is the newest. That version is the behavioural reference, even when the target was cloned from another language. Hardening from test calls lands in the newest sibling, so the origin language falls behind. Diffing against the origin ports nothing or reverts fixes.
2. Inspect the reference completely: prompt text, capability or node prompts, function source with caller-facing strings, opening, closing, silence and voicemail lines, `end_call_msg`, voice, transcriber, pronunciations, pre-formatting, snippets.
3. Read the language's pack in `PACKS.md`.
4. Write a short persona and tone card: who speaks, register, warmth, English-mixing level, how confirmations and objections sound. Confirm it with whoever owns the agent.
5. Clone (`cku agents clone-version`, then check voice and transcriber, since a clone can rewrite them) or open a working version for an in-place addition. Never write into the live version.
6. Re-author every item in the change list. Apply with `cku agents update ... --versions <v>`; read the version back and diff (see `callkaro-cli`).
7. Run the parity diff below. Only the language layer may differ.
8. Simulate in the target language, including switching and every ending. Test calls need fresh approval.
9. Hand over with a short list of lines for a native speaker to check. Record corrections in the pack.

Sweep before blaming the prompt for a wrong-language turn: look for a script that exists nowhere in the config and read the call's chat history (user turns show what the transcriber delivered, assistant turns what the model wrote). A stray third script, one word mixing two scripts, or wrong language only on free-generation turns points at the model, not the wording. See `callkaro-language-switching` and `callkaro-conversational-voice` section 6.

## Language parity diff

To check that two language versions differ only in the language layer:

1. Export both to files outside the repo: `cku agents export <id> --versions <v> --file <path>`.
2. Compare top-level fields one by one.
3. Compare functions and post-call variables by name, then field by field. Watch field types: a variable that is a number in one sibling and text in another changes how approximate answers ("around thirty") are stored; copy it from the newest sibling and say so in the hand-over.
4. Compare the prompt: align lines by leading marker (`5.1`, `-`, `SECTION n`), compare the ASCII tokens of each aligned line with the language name ignored, and compare the count of quoted lines per section. Lines that differ only in script are the language layer. Anything else is drift.
5. To read a reference prompt cheaply, replace its native script (for Telugu, the range U+0C00 to U+0C7F) with a marker and read the English skeleton. Non-Latin text costs many tokens.
6. Re-diff after the write. The final diff shows only quoted-text differences.

A read-through misses small logic edits in prompts of fifty thousand characters or more. The diff found every block one sibling had and the other lacked, and a one-phrase wording gap a read-through missed.

## Cross-language checks that recur

- Closings: every language needs its own `end_call_msg` entries and a per-language closing conditional. A language with no entry cannot hang up. Match script: Roman Hinglish phrases rarely match when the model writes Devanagari. If a persona may add a vocative inside a closing ("sir" in the local script), list the closing's final clause instead of the full line.
- Fillers: stock acknowledgements live in the base prompt, capability prompts, snippets, function source and `end_call_msg`. Grep all five before declaring one removed, and rewrite the prompt examples too, since examples that use a banned word defeat the ban. Function-returned lines are spoken verbatim.
- A word defined as an affirmative in one section must not sit in a non-committal list in another.
- Never pair a language rule with a confidence opt-out ("if you cannot hold it confidently, stay in the last language"). The model takes the opt-out and falls to whichever language the context anchors hardest.
- Hindi anchors that drag a non-Hindi call back: customer name forced into Devanagari, Devanagari-only pronunciations, `hi-IN` voices, Hindi text in function descriptions.

## Status tags

Every pack entry carries one tag.

- `[native-confirmed]`: a native speaker (or the client's own approved wording) confirmed it. Say who and when in the commit or hand-over, not in the pack.
- `[suggested]`: seen in production prompts or inferred from an existing skill, not yet read by a native speaker.

Everything in the current packs is `[suggested]`. None of the source material marks an entry as native-confirmed. A native speaker's correction upgrades the tag; a contradiction replaces the entry.

## Extend a pack

Add rows to the language's section in `PACKS.md`, in the template's structure. New language: copy `TEMPLATE-pack.md`, fill with a native speaker, tag each row. See "How to add to a pack" at the end of `PACKS.md`.

## Files

- `PACKS.md`: Hindi and Hinglish, Tamil, Telugu, Kannada, Malayalam, plus stubs for Marathi, Bengali, Gujarati.
- `TEMPLATE-pack.md`: empty pack template.
