# `cku ai`

AI drafting helpers (needs `cku dashboard login`)

### `cku ai function`

draft function code from a prompt

```
cku ai function [options]

--prompt <text>                    what the function should do
--name <name>                      function name
--description <desc>               function description
--type <type>                      function type
--code <code|@file>                existing code to edit
--vars <csv>                       prompt variables, comma-separated
--chat                             chat-agent function
--json                             raw JSON
```

### `cku ai postcall`

draft post-call config

```
cku ai postcall [options]

--set <json|@file>                 request body, JSON or @file
--json                             raw JSON
```

### `cku ai audit-strategy`

draft an audit strategy for an agent

```
cku ai audit-strategy [options] <agentId>

--prompt <text>                    guidance
--existing <text>                  existing strategy to refine
--json                             raw JSON
```

### `cku ai callflow-summary`

draft a call-flow summary for an agent

```
cku ai callflow-summary [options] <agentId>

--prompt <text>                    guidance
--existing <text>                  existing summary to refine
--json                             raw JSON
```

### `cku ai workflow-code`

draft workflow step code

```
cku ai workflow-code [options]

--prompt <text>                    what the step should do
--name <name>                      step name
--key <key>                        step key
--existing <code|@file>            existing code
--json                             raw JSON
```
