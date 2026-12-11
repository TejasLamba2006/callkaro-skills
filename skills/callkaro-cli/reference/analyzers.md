# `cku analyzers`

call analyzers and audit reports (needs `cku dashboard login`)

### `cku analyzers list`

list call analyzers

```
cku analyzers list [options]

--json                             output raw JSON
```

### `cku analyzers show`

show one analyzer, including its full instruction

```
cku analyzers show [options] <analyzerId>

--json                             output raw JSON
```

### `cku analyzers audit-reports`

completed audit runs

```
cku analyzers audit-reports [options]

--limit <n>                        rows to show (default 25)
--json                             output raw JSON
```

### `cku analyzers audit-strategies`

per-strategy audit rollup

```
cku analyzers audit-strategies [options]

--json                             output raw JSON
```

### `cku analyzers batches`

list batch analysis runs

```
cku analyzers batches [options]

--json                             raw JSON
```

### `cku analyzers batch-create`

start a batch analysis run

```
cku analyzers batch-create [options]

--set <json|@file>                 request body
--json                             raw JSON
```

### `cku analyzers batch-calls`

calls in a batch analysis run

```
cku analyzers batch-calls [options] <batchId>

--page <n>                         page number (default: "1")
--export                           export mode
--json                             raw JSON
```

### `cku analyzers summary`

analyzer summary rollup

```
cku analyzers summary [options] <id>

--batch                            id is a batch audit, not a call analyzer
--severity <sev>                   filter by severity
--dimension <dim>                  filter by dimension
--since <date>                     start date
--until <date>                     end date
--json                             output raw JSON
```

### `cku analyzers calls`

audited calls for an analyzer

```
cku analyzers calls [options] <id>

--batch                            id is a batch audit
--below-80                         only calls scoring under 80
--severity <sev>                   filter by severity
--dimension <dim>                  filter by dimension
--category <cat>                   filter by category
--var-name <name>                  filter by call variable name
--var-value <val>                  filter by call variable value
--sort <sort>                      sort order
--page <n>                         page number
--limit <n>                        rows per page
--json                             output raw JSON
```

### `cku analyzers call`

one call audit in full

```
cku analyzers call [options] <id> <callId>

--batch                            id is a batch audit
--json                             output raw JSON
```
