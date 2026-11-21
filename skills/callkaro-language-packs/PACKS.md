# Language Packs

One section per language. Structure follows `TEMPLATE-pack.md`. Method and status tags are in `SKILL.md`.

Every row is `[suggested]`: it comes from production prompts and from the existing skills, and no native speaker has confirmed it in the material collected so far. Where nothing is collected the section says "not yet collected". Do not fill a gap from general knowledge; ask a native speaker and tag the answer.

Contents: [Hindi and Hinglish](#hindi-and-hinglish) | [Tamil](#tamil) | [Telugu](#telugu) | [Kannada](#kannada) | [Malayalam](#malayalam) | [Marathi](#marathi) | [Bengali](#bengali) | [Gujarati](#gujarati) | [How to add to a pack](#how-to-add-to-a-pack)

## Rules that hold for every pack

- Script: native script for the language's own words, Latin letters for English words, never romanised local words, never English respelled in the local script. [suggested]
- English service words stay English in Latin letters (service, book, slot, date, confirm, call back, number, price, offer, payment, link). [suggested]
- Spoken, not written, verb endings; two short sentences, never one long one; active, not passive. [suggested]
- Persona gender declared once in English in Role. Where the first-person verb does not mark gender, use ordinary forms; never slash forms. [suggested]
- Every closing line, in every language, goes into `end_call_msg`. [suggested]
- Names are written in the script of the reply, except that a name forced into Devanagari on a non-Hindi call pulls the call toward Hindi: apply a Devanagari name rule only to Hindi calls. [suggested]

## Hindi and Hinglish

Status: partly collected.

### Register

- Everyday urban spoken Hindi with English nouns and verbs in Latin letters (Hinglish is the default for most callers). A Hindi sentence with English nouns is Hindi. [suggested]
- Devanagari for Hindi words, Latin for English words, never romanised Hindi. [suggested]
- Gender is marked in the first person (बोल रही हूँ / बोल रहा हूँ), so the persona gender must be declared and every verb kept consistent. No slash forms (सकता/सकती). [suggested]
- Stock acknowledgements ("ठीक है", "अच्छा", opening "जी,", "देखिए") spread through prompts, scripted rows, function-returned lines and closings, and make every turn sound alike. Cap them in the rule, in the examples and in the rows together. [suggested]

### Preferred spoken words

| Written (avoid) | Spoken (use) | Status |
|---|---|---|
| विकल्प | options | [suggested] |
| उपलब्ध | available | [suggested] |
| मासिक | monthly | [suggested] |
| बजट, प्रॉपर्टी (English respelled in Devanagari) | budget, property in Latin letters | [suggested] |

Other pairs: not yet collected.

### English words natives keep in English

Business words inside Hindi sentences: price, offer, payment, booking, slot, service, confirm, link, verification, callback. [suggested]

### Numbers, dates, times, money

- Numbers and years as Hindi number words, not digits; dates in full with month and year; times with morning, afternoon or evening; phone numbers and pin codes digit by digit in groups. Say rupees, not the symbol. [suggested]
- A tool returns dates as year-month-day and times in 24-hour form. That is a value, not a script: say it as ordinary words in Hindi. [suggested]
- TTS: put a space before the punctuation after है or हैं ("valid है ।", "सही है ?"). Glued punctuation is mis-spoken. See `callkaro-voice-agents`. [suggested]
- Day-only date of birth (caller gives the day but not month or year): the line wording is not yet collected. A draft exists and was awaiting a native read. Ask for the missing parts, never fill them.
- Ordinal answers to marital status or diet questions: not yet collected; test them.

### Honorifics and addressing the caller

- One pattern in use: address with जी and आप only, never sir or madam, customer verbs in the neutral आप-plural form. [suggested]
- आप only at the start of a line; a leading "{{name}} जी" opening and "जी" at the start of some rows were kept. Check on a call whether the repeated जी grates. [suggested]
- Relations: one line using "उसका" for every relation can sound curt for a mother, a wife or a respected elder. Use a relation-specific form. The right forms are not yet collected. [suggested]
- Yes-word lists (haan, ji haan, theek hai, bilkul and similar): not yet collected as a native-reviewed list. Keep the list in one section of the prompt and keep the same tokens out of non-committal lists.

### Words the transcriber mishears

- Hindi can land in another script. Never list a language in the transcriber whose script Hindi speech can land in (a Punjabi entry turned Hindi into Gurmukhi). [suggested]
- Replies of three words or fewer ("nahi", "illa", "ledu") are usually the transcriber guessing, not a language change. [suggested]
- Specific mishearing pairs: not yet collected.

### Closing lines

- Write Hindi closings in Devanagari to match what the model writes. Roman Hinglish phrases in `end_call_msg` rarely match a Devanagari reply. [suggested]

## Tamil

Status: partly collected.

### Register

- Chennai urban spoken Tamil, as a customer-care agent from that city would say it. Not literary. [suggested]
- Spoken verb endings: இருக்கு, பண்றேன். [suggested]
- The first-person verb does not mark gender; change only the persona name. [suggested]
- Polite particle -ங்க on short replies and thanks (நன்றிங்க, சரிங்க). [suggested]

### Preferred spoken words

| Written (avoid) | Spoken (use) | Status |
|---|---|---|
| வாகனம் | வண்டி | [suggested] |
| தொடர்பு கொண்டு | call பண்ணி | [suggested] |
| விரைவில் | சீக்கிரம் | [suggested] |

Loan words written in Tamil script make rows sound bookish; keep them in Latin letters (below). Other pairs: not yet collected.

### English words natives keep in English

- Service words in Latin letters with Tamil suffixes attached: "profile-ல", "unmarried-ன்னு சொல்றீங்க", "Help & Support-க்கு போய்", "உங்க profile சீக்கிரமே live ஆகிடும்". [suggested]
- Also: service, book, slot, date, confirm, call back, number. [suggested]

### Numbers, dates, times, money

- Height: a half-foot answer is spoken as "அஞ்சரை அடி" (five and a half feet, five feet six inches); an explicit "five feet five inches" stays five feet five inches. Echo height in the caller's own words and units; do not convert. A decimal answer ("5.5 அடி") is not "5 அடி 6 இஞ்ச்". [suggested]
- Age echo pattern in use: "நீங்க <n> வயசுன்னு சொன்னீங்க, சரியா?". [suggested]
- Dates, times and money phrasing: not yet collected.

### Honorifics and addressing the caller

- உங்க for "your", -ங்க politeness, optional "சார்" as a vocative. A vocative inside a closing breaks a full-line `end_call_msg` match; list the closing's final clause instead. [suggested]
- Relation words seen from callers: தங்கச்சி (younger sister), used as "என்னோட தங்கச்சி". Full list not yet collected. [suggested]

### Words the transcriber mishears

| Heard as | Probably meant | Status |
|---|---|---|
| பஞ்சரா அடி | அஞ்சரை அடி (five and a half feet); the recording was not checked | [suggested] |
| எஸ் (English "yes") | a yes to the previous confirmation, not an answer to the next question | [suggested] |

- Answer a confirmation only after the confirmation turn is closed. A yes spoken in English ("எஸ்") was taken as the answer to the next question in the same turn; do not bundle two questions. [suggested]
- Tamil rejection tokens for correction branches: இல்லை, தவறு, and romanised illai, thavaru. A function parser that lists only English and Hindi tokens will not open a correction mode on a Tamil call, so list them in function code as well as in the prompt. [suggested]

### Closing lines

Final clauses used as `end_call_msg` entries (matched 14 of 14 calls, against 12 of 14 for full lines): [suggested]

- உங்க நாள் நல்லபடியா அமையட்டும்.
- உங்க நேரத்துக்கு நன்றி. வணக்கம்.
- A product-specific completion clause is also fine; keep each clause unique to endings so it never occurs mid-call.

## Telugu

Status: partly collected.

### Register

- Spoken Telugu of the targeted region (ask which). The first-person verb does not mark gender. [suggested]
- Spoken verb endings: ఉంది, చేస్తా. [suggested]

### Preferred spoken words

| Written (avoid) | Spoken (use) | Status |
|---|---|---|
| వాహనం | బండి | [suggested] |
| సంప్రదించి | call చేసి | [suggested] |
| శీఘ్రంగా | తొందరలో | [suggested] |

Other pairs: not yet collected.

### English words natives keep in English

Service words in Latin letters (service, book, slot, date, confirm, call back, number). Suffix patterns: not yet collected.

### Numbers, dates, times, money

Not yet collected.

### Honorifics and addressing the caller

- గారు after a name or role; అండి as the polite particle for addressing the caller. [suggested]
- Relation words and yes-word lists: not yet collected.

### Words the transcriber mishears

- Telugu rejection tokens are missing from function parsers that were written for Tamil, English and Hindi; add them to correction-mode logic. [suggested]
- Re-resolving a Telugu turn as a sound-alike language in a transcriber prompt fights a Telugu entry; when adding Telugu, update the language list on every transcriber and rewrite any transcriber prompt that lists "the only" languages. [suggested]
- Specific word pairs: not yet collected.

### Closing lines

| Line | Use | Status |
|---|---|---|
| మీ రోజు బాగుండాలి. | short close | [suggested] |
| మీ సమయానికి ధన్యవాదాలు, మీ రోజు బాగుండాలి. | close after thanks | [suggested] |

## Kannada

Status: from existing skills only; the source adds nothing.

### Register

- Spoken verb endings: ಇರುತ್ತೆ, ಮಾಡ್ತೀನಿ. First-person verb does not mark gender. [suggested]

### Preferred spoken words

| Written (avoid) | Spoken (use) | Status |
|---|---|---|
| ವಾಹನ | ಗಾಡಿ | [suggested] |
| ಸಂಪರ್ಕಿಸಿ | call ಮಾಡಿ | [suggested] |
| ಶೀಘ್ರದಲ್ಲೇ | ಬೇಗ | [suggested] |

### English words natives keep in English

Service words in Latin letters (service, book, slot, date, confirm, call back, number). [suggested]

### Numbers, dates, times, money; honorifics; transcriber mishearings; closings

Not yet collected.

## Malayalam

Status: from existing skills and one pair of closings.

### Register

- Spoken verb endings: ഉണ്ട്, ചെയ്യാം. First-person verb does not mark gender. [suggested]

### Preferred spoken words

| Written (avoid) | Spoken (use) | Status |
|---|---|---|
| വാഹനം | വണ്ടി | [suggested] |
| ബന്ധപ്പെട്ട് | call ചെയ്ത് | [suggested] |
| ഉടൻ തന്നെ | വേഗം | [suggested] |

### English words natives keep in English

Service words in Latin letters (service, book, slot, date, confirm, call back, number). [suggested]

### Numbers, dates, times, money; transcriber mishearings

Not yet collected.

### Honorifics and addressing the caller

- സാർ / മാഡം used as address. [suggested]

### Closing lines

| Line | Use | Status |
|---|---|---|
| നല്ല ദിവസം ആയിരിക്കട്ടെ. | short close | [suggested] |
| നിങ്ങളുടെ സമയത്തിന് നന്ദി, നല്ല ദിവസം ആയിരിക്കട്ടെ. | close after thanks | [suggested] |

## Marathi

Status: not yet collected. Evidence is only that an agent shipped Marathi rows (with Hindi, English and Bengali) and that a Marathi speaker still needs to read them, because the wording was new and unreviewed. No register, vocabulary, number, honorific or transcriber facts are collected. Build the pack with a native speaker before writing rows.

## Bengali

Status: not yet collected. Same position as Marathi: rows shipped, native read pending. One lineage dropped Bengali from a multi-language agent; the reason is not recorded. Build the pack with a native speaker.

## Gujarati

Status: not yet collected. Only evidence: an agent with `language_switching` off cannot serve Gujarati callers (nor Marathi or Telugu). Nothing about how to write Gujarati lines. Build the pack with a native speaker.

## How to add to a pack

1. Get the entry from a native speaker, or from a call where the line worked or failed. Note which, in the commit or hand-over, not in the pack.
2. Put it in the right section of the language's pack, as a row in the table (instead of, say, status). One entry per line, no prose paragraphs.
3. Tag it `[native-confirmed]` or `[suggested]`. A native speaker confirming an existing `[suggested]` row changes only the tag.
4. If it contradicts an existing row, replace the row. Do not keep both.
5. Generalize: no client, customer, person or agent names, no call IDs, no phone numbers. Describe the use case ("an inbound service-booking agent").
6. Transcriber entries need the heard form and the likely intended word; say whether the recording was checked.
7. A new language: copy `TEMPLATE-pack.md` into a new section, fill only what a native speaker supplies, write "not yet collected" for the rest, and add it to the contents line and the list in `SKILL.md`.
8. After adding, grep the agent's prompt, snippets, function source and `end_call_msg` for the old wording, since a changed word lives in several places.
