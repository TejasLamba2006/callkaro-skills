# Non-interruptible words

`vad_configuration.non_interruptible_words` is a version-level list of caller acknowledgements. The current runtime compares the whole transcript against known phrases, longest match first. It folds case, punctuation and whitespace; Latin transliteration and Devanagari variants still need their own entries.

- `ठीक है।` and `haan ji, got it` match. `ठीक है, लेकिन सुनिए` and `okay, wait please` do not. A non-match still needs to pass normal interruption thresholds. This is not a force-interrupt list.
- This is a guard against cutting off active speech. Do not use it as a rule to ignore a caller answering a question after playback ends. Depending on `clear_buffer_if_not_interrupted`, the runtime can discard or defer a transcript that did not interrupt. Playback can briefly pause while waiting for STT when `pause_on_suspected_interruption` is enabled; resume is not the same as a confirmed interruption.
- Omit the field to inherit the backend list. `[]` explicitly disables phrase filtering. A supplied array replaces defaults, not merges them. Preserve any existing agent-specific entries if you intend to extend its list. V2 validation allows up to 500 phrases, 1 to 60 characters each after trimming.
- Review the deployed version's list before changing it. Test acknowledgement-only speech and new intent spoken during agent audio, then test the same acknowledgement as a standalone answer after audio ends.

## Complete default array

166 entries: English, Latin-script Hindi/Hinglish, then Devanagari. Verified against the Python runtime and Node API defaults. Prefer leaving the field unset unless you need an explicit snapshot or override.

```json
[
  "ok", "okay", "okey", "okie", "k", "kk", "yeah",
  "yea", "yep", "yup", "yes", "hmm", "hm", "hmmm",
  "mhm", "mm", "mmm", "uh huh", "uhhuh", "mm hmm", "umm",
  "um", "uh", "ah", "aha", "oh", "right", "alright",
  "all right", "sure", "fine", "good", "great", "nice", "cool",
  "perfect", "got it", "gotcha", "understood", "i see", "i understand", "correct",
  "exactly", "true", "indeed", "makes sense", "thanks", "thank you", "thank u",
  "thanks a lot", "go on", "go ahead", "carry on", "continue",

  "theek", "thik", "teek", "tik", "theek hai", "thik hai", "teek hai",
  "tik hai", "thike", "theeke", "theek hain", "thik hain", "theek h", "thik h",
  "acha", "achha", "accha", "achcha", "acchha", "achaa", "acha ji",
  "achha ji", "accha theek hai", "achha thik hai", "haan", "han", "haa", "ha",
  "hanji", "haanji", "haan ji", "han ji", "ji", "jee", "ji haan",
  "jee haan", "ji han", "haan haan", "ji ji", "sahi", "sahi hai", "sahi h",
  "bilkul", "bilkul sahi", "bilkul theek", "bilkul thik", "samajh gaya", "samajh gayi", "samajh gaya ji",
  "samjha", "samjhi", "samajh aa gaya", "samajh gae", "chalo", "chaliye", "chalo theek hai",
  "chalo thik hai", "shukriya", "dhanyavaad", "dhanyawad", "hmm ji", "haan bolo", "boliye",
  "bolo", "ok ji", "okay ji",

  "ठीक", "ठीक है", "ठीक हैं", "ठीक जी", "ठीक है जी", "अच्छा", "अच्छा जी",
  "अच्छा ठीक है", "हाँ", "हां", "हा", "हाँ जी", "हां जी", "हाँ हाँ",
  "हां हां", "जी", "जी हाँ", "जी हां", "जी जी", "हम्म", "हम",
  "हूँ", "हूं", "हम्म्म", "सही", "सही है", "बिल्कुल", "बिल्कुल सही",
  "बिल्कुल ठीक है", "समझ गया", "समझ गयी", "समझ गई", "समझा", "समझी", "समझ आ गया",
  "चलो", "चलिए", "चलो ठीक है", "ओके", "ओके जी", "ओह", "धन्यवाद",
  "शुक्रिया", "बोलिए", "बोलो", "आगे बोलिए"
]
```
