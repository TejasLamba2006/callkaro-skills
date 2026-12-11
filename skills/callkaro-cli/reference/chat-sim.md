# `cku chat-sim`

chat agent simulations & test cases

### `cku chat-sim tests`

list chat test cases

```
cku chat-sim tests [options] <chatAgentId>

--json                             raw JSON
```

### `cku chat-sim create`

create a chat test case

```
cku chat-sim create [options] <chatAgentId>

--name <name>                      test case name
--persona <text>                   who the simulated user is
--prompt <text>                    simulated user prompt
--criteria <text>                  success criteria
--model <model>                    model that plays the user (default: chat default; see `cku chat-agents models`)
--secondary-model <model>          fallback model if the primary fails to reply
--mocks <json|@file>               custom-function mocks: [{"name":"fn","response":{},"enabled":true}]; "enabled":false runs the real function
```

### `cku chat-sim update`

update a chat test case (only the flags you pass change)

```
cku chat-sim update [options] <testCaseId>

--name <name>                      test case name
--persona <text>                   who the simulated user is
--prompt <text>                    simulated user prompt
--criteria <text>                  success criteria
--model <model>                    model that plays the user
--secondary-model <model>          fallback model
--mocks <json|@file>               custom-function mocks, replaces the whole list; "enabled":false runs the real function
```

### `cku chat-sim delete`

delete a chat test case

```
cku chat-sim delete [options] <testCaseId>

--yes                              skip confirmation
```

### `cku chat-sim run`

run a chat simulation batch (async)

```
cku chat-sim run [options] <chatAgentId>

--tests <ids>                      comma-separated test case ids
--versions <ids>                   comma-separated chat agent version ids
--name <name>                      run name
--epochs <n>                       times to run each test/version pair (default 1, max 100)
```

### `cku chat-sim runs`

list chat simulation runs

```
cku chat-sim runs [options] <chatAgentId>

--json                             raw JSON
```

### `cku chat-sim results`

results of a chat simulation run

```
cku chat-sim results [options] <runId>

--json                             raw JSON
```
