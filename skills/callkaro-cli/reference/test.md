# `cku test`

live test calls against the real call runtime; you or an LLM play the caller (functions RUN FOR REAL)

### `cku test start`

start a test call and print the agent's opening turn; then `test say` / `test end`

```
cku test start [options] <agentId>

--versions <versionId>             version to test (default: the published one)
--variables <json|@file>           call metadata as a JSON object
--yes                              confirm the real test call without asking
--json                             print {sessionId, callSid, events} as JSON
```

### `cku test say`

send one caller turn and print the agent's reply

```
cku test say [options] <sessionId> <text...>

--timeout <seconds>                wait this long for the agent to finish its turn (default 60)
--json                             print {events, ended} as JSON
```

### `cku test end`

hang up and print the full transcript with function calls

```
cku test end [options] <sessionId>

--json                             print {callSid, events, ended} as JSON
```

### `cku test _serve`

```
cku test _serve [options] <sessionId>
```

### `cku test run`

the CLI plays the caller with an LLM, then grades the call against --criteria

```
cku test run [options] <agentId>

--test <testCaseId>                reuse a saved simulation test case (persona, prompt, criteria, variables)
--persona <text>                   who the caller is
--prompt <text>                    what the caller wants and does in this call
--criteria <text>                  success criteria for the judge; without it the call is not graded
--variables <json|@file>           call metadata as a JSON object (merged over the test case's)
--versions <versionId>             version to test (default: the published one)
--llm <provider>                   openai | anthropic | gemini | deepseek | groq | openrouter | ollama | custom (default: first key found in the environment)
--llm-model <model>                caller model (default per provider)
--llm-url <url>                    OpenAI-compatible base URL (custom provider; key in CKU_LLM_API_KEY)
--judge-model <model>              judge model on the same provider (default: the caller model)
--max-turns <n>                    caller turns before giving up (default 20)
--timeout <seconds>                per agent turn (default 60)
--yes                              confirm the real test call without asking
--json                             print {callSid, endedBy, events, verdict} as JSON
```
