# Deep RCA protocol and the minimal-change ladder

Extends the debug method in `SKILL.md`. Use the protocol when a fix did not work, an issue came back, the same complaint keeps returning, or several calls are involved. Known causes to test as hypotheses: `REFERENCE-failure-modes.md`.

The rule: the first step of every fix is a root-cause analysis, and the fix is written only after the owner of the agent agrees with it.

## Protocol

1. **Restate the problem** in one line: agent, version, the turn that went wrong, what should have happened. Ask for call ids if there are none.
2. **Collect the evidence pack** for each failing call: the failing turns quoted, the active capability or node, log lines around the turn, functions called with results, metadata, post-call values. When several calls are involved, delegate collection to a subagent so raw logs stay out of the main conversation.
3. **Measure scale.** How many calls in the population show it, how many comparable calls do not. State the rate and the sample.
4. **Find every line that already touches the behaviour:** base prompt, active capability or node, snippets, function descriptions, post-call descriptions, configuration. Quote each with its location. Most "missing rules" exist but are overridden, contradicted or unreachable.
5. **List hypotheses**, at least two when the cause is not proven, one per root-cause layer that could explain the evidence (data, design, prompt, function, configuration, transcription, model). For each, write what evidence would confirm it and what would rule it out, then check. A known pattern from the failure-mode reference is the first hypothesis to test, not the answer.
6. **Argue against yourself.** For the leading hypothesis ask what else would produce the same transcript. Rule those out with evidence or say they are still open.
7. **Ask the owner in one batch** whatever the evidence cannot answer: business intent, what the client accepts, whether the behaviour is new, test-call conditions.
8. **Write the report** (template below): symptom, evidence, scale, existing lines, hypotheses with verdicts, root cause and layer, proposed fix on the ladder with its exact token and code delta, risks, how test calls will verify it.
9. **Stop for agreement.** No fix is written until the owner agrees with the root cause.

## Minimal-change ladder

Every fix is minimally invasive: the smallest addition of prompt tokens and function code that reliably removes the root cause. A lean agent is fast, cheap and predictable; every extra rule can contradict another. Climb from the top and stop at the first rung that fixes the root cause.

1. **Fix the data.** Wrong or missing metadata, a pre-call computing the wrong value, a placeholder with no owner or fallback.
2. **Move logic out of the prompt.** A decision the prompt evaluates that a pre-call can decide before the call.
3. **Delete or merge.** Remove the contradicting, duplicated or stale line that overrides the intended one. A fix that removes tokens is the best fix.
4. **Fix the function.** Wrong result, missing gate, unsafe repeat, a description that triggers at the wrong time.
5. **Fix configuration.** `end_call_msg`, language settings, silence, VAD, transcriber, voice.
6. **Edit an existing line.** Make the line that already governs the behaviour literal and unambiguous, in place.
7. **Add a rule**, only when the cause is genuinely a missing instruction. Write it once, in the section where it applies.
8. **Double placement** in prompt and snippet, only for a rule the agent keeps missing after a correct single placement. Never let the two copies differ.

For every proposed fix state the rung, the exact lines added and removed, the net change in prompt size, and why no higher rung works. Never add a rule because one call misbehaved; never fix a symptom whose cause is not shown.

## Report template

```
RCA: <agent name> <agent id> / version <version id>        date

1. SYMPTOM
   What went wrong, at which turn, what should have happened.

2. EVIDENCE
   Calls examined: <call ids>. For each failing call: quoted turns, active
   capability or node, log lines, functions called with results, relevant
   metadata and post-call values.

3. SCALE
   <n> of <N> comparable calls show it (<date range>, <filters>). Calls that
   do not show it and how they differ.

4. EXISTING LINES THAT TOUCH THIS
   <location>: "<quote>"   (base section, capability, node, snippet,
   function description, post-call description, configuration field)

5. HYPOTHESES
   H1 <layer>: <explanation>. Confirms if ... Rules out if ... Verdict: confirmed | ruled out | open
   H2 ...
   Known patterns checked: <entries from the failure-mode reference>.

6. ROOT CAUSE
   Layer: data | design | prompt | function | configuration | transcription | model.
   One paragraph with the evidence that proves it.

7. PROPOSED FIX
   Rung: <1-8> and why no higher rung works.
   Exact change: lines removed, lines added, code diff. Net prompt change: <+/- tokens>.
   Scope: version-level or capability / node <name>.

8. RISKS
   Other branches the change could affect, and how to check them.

9. VERIFICATION PLAN
   Test calls to place (scenario, metadata, expected behaviour, how the call
   should end) and what to read back with `cku calls get`.

10. QUESTIONS FOR THE OWNER
```
