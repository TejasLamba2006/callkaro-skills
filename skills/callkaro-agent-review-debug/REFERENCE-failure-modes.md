# Failure modes: symptom, cause, fix

Known causes for bad calls, found in production audits. Use it at step 3 and 4 of the debug method in `SKILL.md`: a matching entry is the first hypothesis to test, never the answer. Prove it with the transcript, the log and a rerun. Fix on the ladder in `REFERENCE-rca-protocol.md`.

Quote no failing sentence into a prompt, snippet or function description when you fix one of these. See "A wrong example gets spoken" below.

## Find the entry by symptom

| Symptom | Entry |
|---|---|
| Agent speaks the sentence the prompt calls wrong | A wrong example gets spoken |
| Rule stated many times, still ignored | A confidence opt-out defeats the rules around it |
| Refusal fires on valid input, or with no tool call | A ready-made refusal fires without its tool |
| Refusal arrives after the customer already gave the value | Collecting before validating |
| Rebuttal after a question, ladder run at a confused caller | A customer move with no branch |
| Asks what the caller already said | Re-asks or ignores volunteered information |
| Call never ends, or loops to max turns | Call never ends |
| Call cut mid-conversation or right after the wrap-up | Call ends too early |
| Goodbye in the wrong language | Closing in the wrong language |
| Prompt change has no effect | A snippet or copy contradicts the prompt |
| Confirms a different place than said | A closed list snaps clear input |
| Skips the approved script | Scripted agent drifts off script |
| Offers a transfer, SMS or callback nothing performs | Agent promises an action nothing performs |
| Improvised rebuttals, nobody knows how many were given | Model improvises instead of the script |
| Braces or variable names spoken | A raw placeholder reaches the caller |
| Tool gets the wrong argument | A tool is called with the wrong argument |
| Lookup is confident and wrong | A lookup tool returns confident results for wrong input |
| Capability never fires, same block on every call | A pre-call engine silently returns defaults |
| Dials die at 0 seconds | Calls die at 0 seconds |
| Pre-call block silent on live calls only | Pre-call code fails silently in try/except |
| Long wait before the agent speaks, slow turns | Slow to start or slow per turn |
| Disposition always default, empty summary | Post-call analysis silently disabled |
| Wrong price or disposition in the CRM | A post-call price or disposition is wrong |
| Conversion moved, prompt did not | Conversion moves without a prompt change |
| Large share of leads on the wrong version | Leads routed to the wrong version |
| Mid-call jump to another version | Call jumps to another version mid-call |
| Hindi turns on non-Hindi calls | Multilingual agent drifts into Hindi |
| A script nobody configured appears | Wrong language caused by the model |
| Reply language follows a stray transcript script | Transcript script drives the reply language |

## Prompt behaviour

### A wrong example gets spoken

- **Symptom.** The agent says, word for word, the sentence the prompt quotes as the thing not to say. Usually after a rule failed a few times and someone spelled out the observed failure.
- **Cause.** A literal sentence in context is a ready-made candidate. A WRONG label does not stop the model reaching for a finished sentence that fits the moment. Same mechanism as the refusal entry below: a literal string beats a rule about when to use it.
- **Fix.** Delete the wrong string. Show two or three complete correct examples. Give a concrete check, not a principle (look at the sentence before your closing line and match its language). Put the check in `model_response_snippet` or a numbered turn-loop step, where response-shaping rules held and the same rule in the prompt body did not. Prefer positive mechanical rules ("answer in the script they just used") over prohibitions.
- **Safe form.** A word-level contrast (one bookish word and its spoken equivalent) is fine because no fragment is a speakable line. Label worked examples so they cannot be mistaken for a SAY row.

### A confidence opt-out defeats the rules around it

- **Symptom.** A rule repeated many times is ignored every time; the agent does the "safe" thing an escape clause offered. Example: clean Kannada from STT for six turns, every answer in Hindi.
- **Cause.** "If you cannot do X confidently, don't" is the easiest instruction to satisfy, so it wins. The model then falls back to whatever the context anchors hardest (examples, transliterated values, pronunciations, voice language), not a neutral default.
- **Fix.** Turn the opt-out into a positive mechanical rule. Restating the absolute rule does not help. Scope edge-case clauses to the exact edge ("a fifth language the agent does not speak") and say what to do there; a "stay in the language you were speaking" clause written for an edge case reads as general stickiness. Audit the anchors that decide the fallback before blaming the rule text (see language drift below). For post-call fallbacks, phrase them on evidence ("the transcript does not clearly support any code"), not on confidence.
- **Tell which layer failed.** Read `chat_history`, not the flattened transcription. User turns show what STT delivered, assistant turns what the LLM generated. Assistant text in the wrong script clears TTS and STT.

### A ready-made refusal fires without its tool

- **Symptom.** A refusal (hours, date horizon, no match, payment not confirmed) fires on input inside every limit, at unrelated requests, with no tool call. Or an "I don't have that" line fires while the value is in metadata. Or the same refusal repeats.
- **Cause.** Proximity and readiness beat prohibition. A finished sentence printed near the question that provokes it becomes the general reply to input the model dislikes. Rows keyed on prose let the model decide a row applies. Bold "only the tool refuses" rules did not stop it.
- **Fix.**
  1. The validating tool returns the customer-facing wording (a reason and the next question to ask, plus details for follow-ups). Remove limits, windows, holiday lists and refusal lines from the prompt.
  2. If lines must stay, key each on the tool's literal value, keep them in a section reachable only by that value, and state that without a tool call there is no rejection.
  3. Never repeat a refusal. Carve refusals out of any rule that exempts verbatim lines from anti-repetition, in the prompt and in `model_response_snippet`.
  4. For "is this value known" decisions, derive a literal YES or NO flag in the pre-call and branch on it, instead of letting the model judge whether a placeholder looks empty.
  5. For a no-match line, define what "fits", present the default if even one fits, and allow no-match only on zero fits.
  6. Delete orphan lines no branch uses; they keep firing.
- **Test.** Name a value inside every limit and check the tool was called.

### Collecting before validating

- **Symptom.** With "take what they gave, ask for the missing half, then call the tool", the agent asks for the time and then refuses the date. The customer planned around a slot that never existed. Along the way it says it is checking on a turn with no tool call, and names a calendar date nobody returned.
- **Cause.** The ordering rule. The tool already accepted a date alone and returned a needs-time status; the prompt never used it. A prompt that demands a question the model lacks data for makes the model manufacture the data (a date counted forward in its head) and the activity (a lookup that never happened).
- **Fix.**
  1. Send a gated value to its validator the turn it is named, other fields empty. Only the validator's incomplete reply licenses asking for the rest, and say so, or the model reverts to collecting first.
  2. Bind every filler to its tool call. A pause line is legal only in the same turn as the call it covers; if the turn ends in a question, it may not be said.
  3. Name the arithmetic as the violation: a calendar date you calculated is a date you invented.
  4. Keep a rejected-value ledger: a value refused this call stays refused, including when a vaguer later answer lands back on it.
  5. Before routing traffic onto a tool path that has never run, exercise it offline with the real call payload and a scenario matrix.

### A customer move with no branch

- **Symptom.** A rebuttal follows a question. A baffled customer gets the objection ladder. A question about the call itself gets the out-of-scope redirect. A caller who names their own time hears the same two slots again. A bare acknowledgement is taken as acceptance. A prose limit ("stop after one explanation") allowed three.
- **Cause.** Too few buckets. Whatever is neither an answer nor a decline lands in the closest branch that exists: the ladder, a catch-all, or "answer and repeat the offer". The loop is the prompt executing correctly.
- **Fix.**
  1. Add a classification step naming every kind of turn, and let only an explicit no and a reasoned objection advance the ladder. Paste-ready block: `callkaro-conversational-agents/REFERENCE-prompt-patterns.md`.
  2. At every choice point enumerate the customer's moves, including the counter-proposal (they name a value of their own).
  3. Give questions about the call itself (who is calling, how they got the number) their own branch and carve it out of catch-alls. A catch-all absorbs any question without a home and sounds like a refusal.
  4. Acceptance needs evidence. A bare "ok", "done" or "ji" is not acceptance (in Indian English "done" often means "ok"), a condition is not acceptance, and thanks ends the call only as a whole turn.
  5. Answer first: when the caller asks for something you can already give, give it, then ask your open question.
  6. Name every rung and its count (clarify once, then close). A labelled ladder is obeyed; a prose limit leaks.

### Re-asks or ignores volunteered information

- **Symptom.** The customer answers before the question is asked, often inside an objection, and the agent asks anyway ("I already told you"). Or the customer volunteers a trigger mid-call (buying a new car) and the matching pitch, reachable only at the end of a path, never fires.
- **Cause.** A never-re-ask rule does not cover information given before the ask: the model never asked. An unconditional imperative in the selected branch ("ask roughly when it was done") beats any global rule. A trigger with no mid-call home is never consumed.
- **Fix.**
  1. Write the precondition into the branch imperative itself ("if they have not said when, ask").
  2. Attach the check to the line-delivery contract: never put a question the call already answered; drop it, keep the rest of the line, use their value, move to the first thing still missing.
  3. Word the global rule to cover facts that arrive inside a refusal, complaint or question. Compute "what is still missing" after absorbing the turn; one turn often does two things.
  4. Where the prompt quotes a record at the customer, say their word about their own item is newer than the record. Never quote the record twice or ask them to prove it.
  5. Give volunteered triggers a base-level rule that applies in every capability.
  6. A deliberate confirmation needs its carve-out stated everywhere a never-ask-twice rule could delete it.

### A closed list snaps clear input onto the nearest entry

- **Symptom.** STT transcribed the caller correctly and the agent confirms a different entity that is on the prompt's list (another college, a similar area name, changed sector numbers). Lookup gets non-Roman arguments after the list is removed.
- **Cause.** A closed list in a prompt acts as a magnet, not a reference. "Offer the best match from the table when nothing matches cleanly" tells the model to remap unlisted but clear input. Lists in non-Latin script also cost many tokens.
- **Fix.**
  1. Clarity gate first: a well-formed entity that fits the context is that entity; take it verbatim and confirm. State that remapping a clear name is a failure, described, not quoted.
  2. For garbled input, give domain reasoning and offer the guess as a question.
  3. Add a safety valve: not having heard of a place is not a reason to change it. Add a separate trigger for well-formed but impossible names, or the valve makes the model take them literally.
  4. If a list must stay, mark it reference only and never closed ("etc." on rows), use a listed name only at about 90 percent similarity or on an exact "also heard as" alias, and never let indentation double as an alias marker.
  5. State the script of tool arguments (Roman script for lookups) once no list provides it.
  6. An STT keyword list is a separate, legitimate decision.

### Scripted agent drifts off the script

- **Symptom.** The agent paraphrases mandated dialogue, skips the mandated opening, or on an ordinary turn asks the only question its section contains, which belongs to an exception branch. Or asks for data already on record.
- **Cause.**
  - An "intent, not dialogue" policy copied from an open-script agent forbids reciting a mandated script.
  - A global "never reuse a sentence" anti-repetition rule fights verbatim lines, in the prompt or `model_response_snippet`.
  - A rewrite turned each step's line into an abstract GOAL while the exception tables kept concrete lines; with one question per turn required, the model took the only question present.
  - `speakfirst` was changed and the mandated opening stopped being spoken.
- **Fix.** Two tiers: SAY lines said as written, everything else phrased freely, with anti-repetition scoped to the second tier in the prompt and the snippets. Keep all dialogue in the prompt; pre-calls inject data only, never paraphrased strategy. Give every happy-path step a SAY or SHAPE line (count SHAPE against GOAL lines per section to find steps without one). Check `speakfirst` and the opening message after any rewrite.

### Model improvises instead of delivering the selected script

- **Symptom.** With all scripts for the caller's cohort pre-resolved into the prompt, the agent paraphrases or invents rebuttals, sometimes arguing against the business, and nobody knows how many were delivered. In one audit a full script was spoken on about 1 call in 4, and two rounds of prompt instruction failed on two different models.
- **Cause.** A block of ready scripts is raw material, not a sequence.
- **Fix.** When one script per turn is mandatory and the count gates the next step, serve each from an in-call tool that returns the next ranked script and records the count. The tool's count is the authority for escalation gates. An alternative (a numbered ladder rendered by a pre-call, count read from history) was recorded untested on real calls; treat it as unconfirmed.

### Agent promises an action nothing performs

- **Symptom.** The agent offers to connect the customer and fails mid-transfer, or scripted lines promise an SMS, callback or message that no function sends.
- **Cause.** Lines copied from a scope document or earlier design outlive the capability behind them. The model delivers what the script says.
- **Fix.** For every promise in the prompt (transfer, callback, message, follow-up) name the function or downstream process that delivers it; if none, cut or rephrase. When a capability is removed, replace its branches with what the agent can do: note the request, name the owning team, promise only a callback the team will make, return to the flow, redirect topics outside the client's scope. Flag remaining unbacked promises before go-live. A cut that departs from the SOW may need client sign-off.

### A snippet or copy contradicts the prompt, or one side of a coupling changes alone

- **Symptom.** The prompt says do X and the agent does not; a fix "does not take"; a procedure behaves differently by capability. A capability degrades after a certain point, a disposition stops firing or always downgrades, a prompt branch waits for a status the function never returns, a renamed line sends the wrong text.
- **Cause.** Snippets restate rules independently of the prompt and reach the model with it. Procedures copied into several capabilities drift apart. Contracts between prompt, function and post-call are implicit strings and keys that nothing validates; the stricter or more prominent copy wins.
- **Fix.**
  1. After any behaviour change, grep every snippet, function description and capability for the feature noun, the rule verbs ("never", "always") and any count. `cku agents get <id> --versions <v> --json` holds them all in one document. Re-grep after a rename.
  2. When two copies of a procedure exist, diff them. If neither is a superset, merge into one shared section and have an owner review the merge.
  3. Check token lists against each other: a word defined as an affirmative must not sit in the non-committal list.
  4. Every function a prompt names must be in the version's or capability's `functions`. Diff names.
  5. Status strings in prompts must match function returns exactly (an `outside_hours` branch waiting on a function that returns `out_of_hours` never fires).
  6. When the flow stops collecting a field, update every post-call description and resolver gate that depended on it.
  7. Before porting a function, grep every `metadata.get("...")` key it reads against the target's own data pre-call. Similarly named keys are distinct keys.
  8. Before repurposing a named line or ID, grep every reference to it. Check follow-up end conditions are reachable given the main flow.
  9. Settings can contradict the prompt too: `gender_prompt_snippet` set while `detect_gender` is false, or `auto_reschedule` off while the prompt offers callbacks.

## Endings

Rules for `end_call_msg` are in `callkaro-voice-agents` (substring match, exact script). The entries below are the prompt-side causes.

### Call never ends

- **Symptom.** `ended_by: max_turns` in simulations, or live calls open until the customer hangs up. The branch spoke its own mandatory sentence (do-not-call, abuse, callback confirmation) and stopped.
- **Cause.** Calls end only when the agent speaks an `end_call_msg` phrase. A branch ending on its own mandatory sentence feels finished. "Then close with a line from section X" is a pointer, and the model drops pointers under pressure. A paraphrased closing never matches. A closure owned by a tool, with the spoken line forbidden, leaves no exit when the tool does not fire (in one audit the tool fired in 0 of 3 real calls and calls ended only when the model broke the ban).
- **Fix.** Put the closing phrase inline in each terminal branch's own SAY block, joined to the branch's mandatory line, one row per language. List the endings as a closed set ("a call ends at one of these and nowhere else"). Audit by listing every terminal branch and grepping each for a literal `end_call_msg` string. Swap any near-miss phrase for the listed one. Do not hand closure to a tool.

### Call ends too early

- **Symptom.** The call drops mid-conversation, right after the wrap-up before the caller can reply, or whenever the agent says a short listed word.
- **Cause.** An `end` function lets the model escape a hard turn (a description forbidding it did not hold; one restore was used to hang up on a pushy customer). A bare fragment such as "bye" in `end_call_msg` fires anywhere. Wording that frames the wrap-up as the "closing", or asks for "standalone final sentences", pulls the end phrase onto the wrap-up turn.
- **Fix.** Use no `end` function. Remove bare fragments from `end_call_msg`. Make the close two turns: wrap-up, a mandatory pause, the end phrase only after the caller acknowledges. Remove the wording that pulls the phrase forward and add a consequence-framed snippet rule. If it still glues on, drop the appended phrases from `end_call_msg`. A platform silence prompt can fire during the post-wrap-up pause even when the prompt says to wait.

### Closing in the wrong language

- **Symptom.** A fully Hindi call ends in English, an English call closes in Hindi, an English read-back is followed by a Hindi goodbye, a newly added language cannot hang up, or listed phrases are Roman Hinglish while the model writes Devanagari so they almost never match.
- **Cause.** `end_call_msg` is a flat list of triggers with no language metadata; the model picks by salience, not by the call's language. The substring match is exact to the script.
- **Fix.** With `language_switching: true`, cover every language in `end_call_msg`, in the script the model writes. Write the closing rule as a conditional naming each line and its language (a preference to "close in the language of the call" was not enough). Never mix two languages in the closing turn; the read-back is in the goodbye's language. Verify with `ended_by: end_call_msg_match` and the script of the final turn. Adding a language to `end_call_msg` is a high-risk edit: sim it.

## Data, placeholders and functions

### A raw placeholder reaches the caller

- **Symptom.** The caller hears braces or a variable name, often inside a line the agent was told to say as written.
- **Cause.** A `{{var}}` whose metadata key is absent is not substituted; a key present with an empty string substitutes cleanly. A `{var}` emitted by a top-level pre-call substitutes into the base prompt; one emitted by a capability-level pre-call reaches other capability prompts, with no evidence it reaches the base prompt. A `{block}` whose filling function is missing from the version is spoken raw. Prompt instructions do not beat a literal token in a line the model must reproduce. With `insert_metadata_in_prompt` false, one audit saw 24 of 112 placeholders unrendered; the mechanism was not isolated (unconfirmed).
- **Fix.** In the `update_call_data: true` pre-call, set every placeholder key the script uses to a safe value when absent (a generic noun for names, `""` for the rest). Build every placeholder the base prompt uses in a top-level pre-call. Grep the prompts' placeholder names against the `source_code` of the version's pre-calls; each needs a filler in the version. Verify on a live test call (`cku test start`): simulations never substitute metadata.

### A tool is called with the wrong argument

- **Symptom.** The tool receives the spoken form instead of the system form (a Devanagari name where the CRM needs English), every possible value for a filter, a number the customer typed or the model invented, or text in a script the backend cannot parse. One lead-typed number made a status tool report "paid", and the bot told the lead the payment succeeded.
- **Cause.** When building a call the model reads the tool schema (signature and docstring) and the rule that triggers the call. A variable list elsewhere in the prompt loses to them. A docstring that never says "leave empty when unknown" invites filling everything.
- **Fix.** Edit the argument's docstring line and the triggering rule, on every node or capability that carries the tool. Expose the correct value under a name the model can reference (a pre-call that transliterates in place loses the original). Say what to pass when unknown (leave it empty). State the language and script of arguments; a parser that reads English needs "translate first" in its docstring. Never expose a test-only parameter to the model; it will fill it. Verify on a live test call through `functions_called[].parameters`, not in a sim.

### A lookup tool returns confident results for wrong input

- **Symptom.** The agent confidently offers results for a place the caller did not mean, or results that ignore the caller's filters; repeating the lookup changes nothing. Unserved cities returned other cities' stock as success.
- **Cause.** The backing API was a fuzzy geocoder that never answers "unknown": it returns the nearest match. The honest signal (resolved place and city in the response) was discarded by `source_code`. Filters were built and never added to the request, the cache keyed on location and city only, and there was no sort or slice.
- **Fix.** Read the function's `source_code` and probe its API with garbled, unlisted and unserved inputs before trusting it; record what it misresolves. Return the resolved place and city so the agent can confirm or reject them. Send the filters, or narrow in the prompt from the full payload. Key any cache on every input that changes the result.

### A pre-call engine silently returns its defaults

- **Symptom.** A capability never fires, a strategy block reads the same on almost every call, a greeting takes its fallback branch on most calls. Nothing errors.
- **Cause.** The computation sits after an early return most call types hit (so outbound calls fall through to defaults). A `preFormatVariables` `Custom:` rule forcing a flag always TRUE overrides the engine's decision. A pre-call reads a key another branch sets only behind a gated fetch. Stale input data (an expired price window) empties a needed value.
- **Fix.** Check the distribution of every computed block or flag across real calls, not its null rate: one value on almost every call is a dead engine. Move the computation above any early return or compute its inputs on every path. Never use `preFormatVariables` as a routing switch. Make each pre-call derive what it needs itself instead of reading another branch's output. Report the stale-input cohort separately; it is a dialing problem, not a prompt problem.

### Calls die at 0 seconds

- **Symptom.** `hangup_reason: PRE_CALL_FN_FAILED`, `call_duration: 0`, no transcript.
- **Cause.** `update_call_data` decides how the runtime calls the function (see `callkaro-voice-agents/REFERENCE-function-runtime.md`): true calls `fn(call_data)`, false calls `fn(metadata, system_prompt)` and expects a string. A body saved with the wrong flag dies on a positional-argument TypeError. It runs clean locally, so reading the code never finds the fault. Saving through the dashboard function editor resets the flag to its default false.
- **Fix.** Dump the version (`cku agents get <id> --versions <v> --json`) and compare each pre-call's flag with its signature, and its key set with an unaffected version. A re-saved function carries extra keys (`to_number`, `api`, `method`, `parameters`, `execute_while_switching` and similar) and may sit at the end of the array; that shape plus a flipped flag is the fingerprint. Restore the flag and send the full functions array. In simulations the same TypeError appears for every `update_call_data: true` function: a harness artifact, not an outage.

### Pre-call code fails silently in try/except

- **Symptom.** On a live call a pre-call block yields neither its result nor its own diagnostic keys while later code runs. The same code passes every local scenario.
- **Cause.** The block raised and the `except` logged it away. Likely trigger: the runtime rejects constructs that run fine locally; the exact rule is unknown (unconfirmed). One case used a nested `def`, generator expressions and `set()`.
- **Fix.** Keep pre-call bodies to plain constructs: plain loops, no nested `def`, no comprehensions or generator expressions, no `set()`. In the `except`, write the exception text into a non-underscore metadata key (underscore keys are deleted before the call record is saved). Read a missing invented key as "the code never reached this line".

### Slow to start or slow per turn

- **Symptom.** A long wait before the call rings or the agent speaks; slow turns throughout.
- **Cause.** Pre-calls run one at a time before the call connects and are absent from `functions_called`, so their cost shows only as time-to-first-ring. A placeholder is constant as stored but substituted before the call, so the cacheable prefix ends at the first substitution: one placeholder in the role line capped the prefix at about 11 percent of a 44 KB prompt, re-processed every turn.
- **Fix.** Check `caching_strategy` is not `"none"` first; restructuring buys nothing while caching is off. Merge pre-calls to at most two, one per protocol. Move the data section to the end and rewrite scattered inline uses as constant references ("the dealership named in section 3.3"). Keep subsection labels and leave a constant stub where a block was; renumbering breaks cross-references for no gain. Move a verbatim line that carries a value into the data section and point to it. Add later variables below the first existing placeholder. One audit went from 5 pre-calls to 2 and from about 11 to 96 percent cacheable.

## Post-call

### Analysis silently disabled

- **Symptom.** `conversion_status` always false, `disposition_reason` equal to the default reason on every call, empty detailed summary, extracted variables at defaults. Post-call functions still fill a few fields, which disguises the outage.
- **Cause.** `post_call_strategy` maps duration buckets to a model or to `DEFAULT_VALUES`, which skips analysis for the bucket. With every bucket on `DEFAULT_VALUES` no call is analysed. `postcallmodel` is only the fallback when the object is empty.
- **Fix.** Filter calls over 30 seconds and count those whose `disposition_reason` differs from the default: healthy is about 100 percent, disabled is 0. Put real models on the buckets that matter (see `callkaro-post-call`). Check this after any post-call change and at the start of any audit.
- **Watch.** `only_agent_turns: DEFAULT_VALUES` skips exactly the calls where the customer never spoke, often the failing ones; in one audit the 11-30 second bucket was only 17 percent analysed. Account for that before quoting failure rates. A change of post-call model changes the labels (one small model labelled about 62 percent of callback-confirmed calls as converted against 96 to 98 percent on others): tabulate `post_call_x_model_used` by day.

### A post-call price or disposition is wrong

- **Symptom.** The CRM gets the old offer although the call closed higher, a zero price, an approval equal to the whole price, or a disposition contradicting the call.
- **Cause.** The price lookup scanned `functions_called` for a numeric key the in-call function never emitted (it returned only a words string), so the primary path was dead code. The fallback used stale CRM fields. Cleanup deletes `_` keys and post-call order cannot be controlled, so reads of `_` metadata race the cleanup. A missing baseline gave a zero price and an approval equal to price minus zero. A flag extracted from an early turn outranked the later outcome in the resolver (a first-turn wrong-number flag beat a callback later scheduled by a third party).
- **Fix.** Emit a numeric price field from every branch of the in-call price function, recovery branches included. Take the chronologically last price event in `functions_called`, then the CRM offered price, then the CRM baseline. Guard a zero or missing baseline: approval 0. Where no price was pitched, leave CRM keys unwritten rather than zero so the CRM can tell "no offer" from "zero approval". Order disposition precedence so later outcomes beat early-turn extractions and phrase fallbacks on evidence. Verify by replaying the real call payload plus a scenario matrix. Sibling negotiation agents share templates for these functions: check every sibling for the same causes.

## Language

### Multilingual agent drifts into Hindi

- **Symptom.** Hindi turns on calls that have nothing to do with Hindi, often a SAY block's Hindi row spoken verbatim on a turn in another language. A build with no Devanagari in its prompt announced in Hindi, four times in one call, that it spoke only two other languages.
- **Cause.**
  - `preFormatVariables` with `Latin:Devanagari` on the customer name puts Devanagari into the opening of every call.
  - Hindi is the default Indic fallback of some models.
  - A four-word rule is a switch rule, not a retention rule; on weak-signal turns (short reply, number, correction) nothing binds the language.
  - The visible failure is row misselection: a prompt that warns only about taking the English row has no guard against the Hindi row.
  - Aggravators: `temperature: 2`, Hindi-only blocks without per-language rows, a "three words or fewer never changes the language" clause, a stated row count that exceeds the rows. Voices and pronunciations all set to Hindi anchor the fallback.
- **Fix.** Drop the `Latin:Devanagari` rule unless the call is in Hindi. Put a lock at the top of the prompt: one named current language, exactly one thing that unlocks it, and a list of what never does (short replies, loan words, numbers, tool results, the name in any script, other scripts in the prompt). Tie-break: if unsure, it is the language of your own previous turn. State that taking the wrong row of a SAY block is a language switch, and put that guard at the SAY block, not only in `language_switch_snippet`. Give every hardcoded line per-language rows and check stated row counts. See `callkaro-language-switching`.
- **Watch.** It reproduced on every version of a lineage, including one believed clean. Before blaming a prompt edit, pull two or three long calls on the previous version and count assistant turns per script.

### Wrong language caused by the model

- **Symptom.** Wrong-language turns persist after the language was removed from the config; absolute language rules lose.
- **Cause.** The model reaches for arbitrary languages. Tells: a third script nobody configured appears; script mixing inside one word; the wrong language only on free-generation turns (tool-result phrasing, re-asks, objection answers), never on turns backed by a SAY row; the customer asks for a language and the agent leaves it two turns later.
- **Fix.** Sweep the version JSON by Unicode range and read the transcript for a script that exists nowhere in the config. If one appears, swap the model first; more rules cannot fix this. Then clean the prompt traces, because they widen the opening. Classify each by whether it reaches the context window: a function `description` reaches it every turn and is the biggest anchor; `source_code` is server-side; `customPronunciations` is TTS-only (prove it from stored turns).

### Transcript script drives the reply language

- **Symptom.** The agent answers in a language nobody configured, or answers a vernacular turn in English.
- **Cause.** A transcriber on an "unknown" language setting wrote some user turns in stray scripts, and a "mirror the caller's last turn" rule replied in that script. Translation mode breaks implicit switching: a Tamil turn rendered as English makes the LLM answer in English. A `transcriber_prompt` that names the agent's languages as the only ones fights a later language addition.
- **Fix.** Where "unknown" stays, constrain it in `transcriber_prompt`: resolve every utterance to the nearest allowed language, never translate. Keep the mode `codemix`, not `translate`. When adding a language, update `transcriber_language` on every transcriber and rewrite any transcriber prompt that lists languages.

## Routing and outcomes

### Conversion moves without a prompt change

- **Symptom.** Conversion drops or jumps on a version whose prompt did not change, or two sibling versions differ far more than their content does.
- **Causes seen in audits.** Live config edited in place under the same published pointer (model, temperature, STT, TTS, post-call model), each swap leaving behavioural fingerprints (one audit saw a spelling rule's adherence fall from 73 to 3 percent after an LLM swap). Dial inflation: conversions flat while dials per lead rise. Language-transfer legs attributed to the destination version. Post-call model drift changing labels. Routing gaps. Connected calls with zero customer turns labelled as disengaged customers (27.7 percent of connected calls in one audit). Client-side write-back failures that look like version faults (a webhook 403 on only some versions with a byte-identical URL meant the CRM rejected those leads' client records).
- **Fix.** Sample one call per day and diff its `configuration`; tabulate `post_call_x_model_used` by day. Date behaviour fingerprints (greeting turn count, spelling rules, confirm-question rate) against the config timeline. Compare window conversion with the daily chart; track dials per lead and dials to leads that already converted. Build a per-dial-index conversion table before calling retries wasteful. Separate zero-customer-turn calls before reading disposition shares. Recommend clone plus A/B instead of in-place edits.

### Leads routed to the wrong version

- **Symptom.** A large share of dials reaches a version that does not fit the lead (English for Hindi-belt cities), converting far worse (0.65 against 2.3 percent in one audit, with 55 percent of dials on the wrong one).
- **Cause.** A lead matching no rule falls to `publishedVersionsByLanguage` for whatever language the CRM stamped. Rules evaluate the dial payload, so a key filled in later never matches.
- **Fix.** End every `advancedAbTestRules` chain with an unconditional rule. For a rule that fires on about half the leads, check the key is in the payload at dial time, not only in the CSV export.

### Call jumps to another version mid-call

- **Symptom.** Mid-call the agent uses another version's lines or functions, or plays transfer lines and restarts in the same language, and the customer hangs up.
- **Cause.** The language switch tool continues the call on the version published for the target language. With no rules governing it, the model also calls it for the language it is already speaking. In one case `language_switch_snippet` had been repurposed as a style guide with no tool rules.
- **Fix.** On a single-version multilingual agent, empty `switchableLanguages` and rely on `language_switching: true` plus prompt rules. Where the tool must stay, put rules for when it may be called in `language_switch_snippet` (copy a working sibling's). See `callkaro-voice-agents` and `callkaro-language-switching`.
