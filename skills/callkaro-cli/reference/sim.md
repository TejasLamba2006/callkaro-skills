# `cku sim`

agent simulations & test cases

### `cku sim tests`

list test cases

```
cku sim tests [options] <agentId>

--json                             raw JSON
```

### `cku sim create`

create a test case

```
cku sim create [options] <agentId>

--name <name>                      test case name
--persona <text>                   who the simulated caller is
--prompt <text>                    simulated user prompt
--criteria <text>                  success criteria
--model <model>                    test LLM model (default: platform default; see `cku sim models`)
--variables <json|@file>           testVariables: a JSON object of name -> value (non-strings are stringified)
--functions <json|@file>           a JSON array of {"name":"fn","mock":true,"response":{}}; "mock":false runs the REAL function (never for WhatsApp functions)
--real-functions                   run every agent function for real (mock:false), like switching every Mock off in the dashboard; --functions entries win by name
--versions <versionId>             with --real-functions: read the functions from this version (default: the agent's default version)
```

### `cku sim update`

edit a test case (only the fields you pass are sent)

```
cku sim update [options] <testCaseId>

--name <name>                      test case name
--persona <text>                   who the simulated caller is
--prompt <text>                    simulated user prompt
--criteria <text>                  success criteria
--model <model>                    test LLM model
--variables <json|@file>           testVariables: replaces the whole map
--functions <json|@file>           function list, replaces the whole list; entries are {name, mock?, response?}, "mock":false runs the REAL function
--real-functions                   replace the list with every agent function run for real (mock:false); --functions entries win by name; needs --agent
--agent <agentId>                  agent to read functions from (for --real-functions)
--versions <versionId>             with --real-functions: read the functions from this version
```

### `cku sim models`

models that can play the simulated caller

```
cku sim models [options]

--json                             raw JSON
```

### `cku sim delete`

delete a test case

```
cku sim delete [options] <testCaseId>

--yes                              skip confirmation
```

### `cku sim run`

run a batch simulation (async)

```
cku sim run [options] <agentId>

--tests <ids>                      comma-separated test case ids
--versions <ids>                   comma-separated version ids
--name <name>                      run name
--epoch <n>                        times to run each test case (default 1)
--wait                             block until every result is in; exit 1 if any test fails
--timeout <seconds>                with --wait, give up after this long (default 600)
--json                             with --wait, print the results as a bare JSON array
```

### `cku sim runs`

list simulation runs

```
cku sim runs [options] <agentId>

--json                             raw JSON
```

### `cku sim results`

results of a simulation run

```
cku sim results [options] <batchId>

--json                             raw JSON
--wait                             block until the batch has all its results (needs --agent)
--agent <agentId>                  with --wait, the agent the batch belongs to
--timeout <seconds>                with --wait, give up after this long (default 600)
```

### `cku sim draft-from-call`

AI-draft a test case from a real call (needs `cku dashboard login`)

```
cku sim draft-from-call [options] <callId>

--version <versionId>              agent version the call ran on
--no-metadata                      leave out call metadata
--no-functions                     leave out function mocks
--save                             save the draft as a test case
--json                             raw JSON
```

### `cku sim generate`

AI-draft a test case from a hint (needs `cku dashboard login`)

```
cku sim generate [options] <agentId>

--hint <text>                      scenario to test
--version <versionId>              agent version
--save                             save the draft as a test case
--json                             raw JSON
```

### `cku sim variables`

saved variable sets for test cases (needs `cku dashboard login`)

### `cku sim variables list`

list saved variable sets

```
cku sim variables list [options] <agentId>

--json                             raw JSON
```

### `cku sim variables show`

show one saved set

```
cku sim variables show [options] <agentId> <nameOrId>

--json                             bare variables object
```

### `cku sim variables create`

save a variable set

```
cku sim variables create [options] <agentId> <name>

--variables <json|@file>           a JSON object of name -> value
```

### `cku sim variables delete`

delete a saved set

```
cku sim variables delete [options] <agentId> <nameOrId>

--yes                              skip confirmation
```
