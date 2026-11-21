# Prompt patterns

Paste-ready text for failures that recur across agents. Each entry: what it fixes, the block, where it goes, how to test.

## Classify the customer's turn before replying

**Fixes.** A rebuttal delivered right after a customer question, the objection ladder run at a confused customer, a bare "ok" taken as acceptance, the agent re-asking its question while the caller asks something else. Cause: no named bucket for every kind of turn, so a question, a confused "kya?" or a bare "ok" lands in the nearest branch that exists, usually the ladder or a repeat of the last offer. Background: `callkaro-agent-review-debug/REFERENCE-failure-modes.md` (entry "A customer move with no branch").

**Use for.** Objection ladders, negotiation, scripted flows with refusal handling. Skip it for a one-question form with no branching.

### The block

Replace the angle-bracket parts. Keep the letters and the order.

```
BEFORE EVERY REPLY, SILENTLY NAME THE CUSTOMER'S LAST TURN AS EXACTLY ONE OF:
A  ANSWER      it gives what your last question asked for
B  QUESTION    it asks something (the offer, the call itself, you, the process)
C  CONFUSION   it shows they did not follow, or asks you to say it again
D  NOISE       a filler or acknowledgement with no content ("hmm", "ok" alone)
E  OWN VALUE   they name a figure, time or choice of their own instead of picking yours
F  EXPLICIT NO a plain refusal of what is on the table
G  OBJECTION   a refusal with a reason

THEN DO ONLY WHAT THAT NAME SAYS:
A  take the value and move to the first step still open. Do not ask it again.
B  answer it in one line, then return to the open step in the same reply.
C  say the point once more in simpler words. This is not a rung of the ladder.
D  carry on with the step you were on. It is not acceptance.
E  work with their value first, then make your move.
F, G  the only two that advance the ladder: <rung 1 name>, then <rung 2 name>, then <close>.
Acceptance needs a clear yes to <the exact thing offered>. A condition is not acceptance.
A turn that fits no letter cleanly is B or C, never F or G.
```

### Where it goes

- Step 1 of the numbered turn loop in the base prompt (Section 0B), or Section 0 where the agent has one. About 1,100 characters.
- On a multi-capability agent put the full block in the base prompt and one line in each capability that owns a ladder: "classify the turn as in step 1; only F and G advance the rungs below".
- Name the rungs of the ladder and their count in the same capability (clarify once, then close). A labelled ladder is obeyed; a prose limit leaks.
- One full copy plus short pointers. Do not copy the block into every capability: copies drift apart.

### Test it before keeping it

One case per letter, simulated or placed on the version you changed:

1. B: ask who is calling. The reply answers and returns to the open step; no rebuttal is spoken.
2. C: say "samajh nahi aaya". The reply restates in simpler words; the ladder does not move.
3. D: answer only "ok" to an offer. The agent does not treat it as a yes.
4. E: name your own time or price. The agent works with it before offering its own.
5. A: give the asked value unprompted, early. It is never asked for again.
6. F then G: the ladder moves one rung per turn and ends at the close.

Read each with `cku calls get <id>` and check the turn after the test message. Simulations have blind spots (metadata is not substituted, filler and silence behave differently): prefer live test calls (`cku test start`) for D and C.

### Never

- Add a "wrong" example sentence to show a bad reply. The block shows only the classification and the action.
- Add an escape such as "if unsure, do what feels right". The last line gives the mechanical default.
