# `cku audit-strategies` (alias: audit)

AI Auditor audit strategies

### `cku audit-strategies list`

list audit strategies for an agent

```
cku audit-strategies list [options] <agentId>

--json                             raw JSON
```

### `cku audit-strategies get`

show one audit strategy

```
cku audit-strategies get [options] <agentId> <strategyId>

--json                             raw JSON
```

### `cku audit-strategies filter-options`

drop-off reasons, postcall filters, and hangup reasons available for the agent

```
cku audit-strategies filter-options [options] <agentId>

--json                             raw JSON
```

### `cku audit-strategies models`

list allowed audit models

```
cku audit-strategies models [options]

--json                             raw JSON
```

### `cku audit-strategies create`

create an audit strategy

```
cku audit-strategies create [options] <agentId>

--name <name>                      strategy name
--strategy <text>                  free-text audit instructions for the LLM auditor (required)
--active                           activate immediately (default: inactive)
--disable                          keep inactive (this is already the default on create)
--model <provider/name>            audit model, from `cku audit-strategies models` (default callkaro/krishna-2.5)
--pct-per-hour <n>                 percentage of eligible calls to audit each hour (default 100)
--max-per-hour <n>                 max calls to audit per hour, 0 = no limit (default 0)
--retranscribe                     retranscribe audio before auditing
--set <json>                       JSON (or @file.json) for audit_filters/postcall_filters/extra_variables/llms
```

### `cku audit-strategies update`

update an audit strategy (only named fields change)

```
cku audit-strategies update [options] <agentId> <strategyId>

--name <name>                      strategy name
--strategy <text>                  free-text audit instructions for the LLM auditor
--active                           activate the strategy
--disable                          deactivate the strategy
--model <provider/name>            audit model, from `cku audit-strategies models`
--pct-per-hour <n>                 percentage of eligible calls to audit each hour
--max-per-hour <n>                 max calls to audit per hour, 0 = no limit
--retranscribe                     retranscribe audio before auditing
--set <json>                       JSON (or @file.json) for audit_filters/postcall_filters/extra_variables/llms — merged onto the existing strategy
```

### `cku audit-strategies batches`

audit batches (results): strategy, agent, status, calls, average score

```
cku audit-strategies batches [options]

--agent <id>                       only this agent (comma-separate several)
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--page <n>                         page number
--page-size <n>                    page size
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku audit-strategies strategy-reports`

audit results rolled up per strategy

```
cku audit-strategies strategy-reports [options]

--agent <id>                       only this agent (comma-separate several)
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--page <n>                         page number
--page-size <n>                    page size
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku audit-strategies report`

one batch's audit report: metrics and its audited calls

```
cku audit-strategies report [options] <id>

--by-strategy                      the id is an audit strategy id (all its batches) instead of a batch id
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--page <n>                         page number
--page-size <n>                    page size
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku audit-strategies summary`

score, severity and category breakdown for a batch (or a strategy with --by-strategy)

```
cku audit-strategies summary [options] <id>

--by-strategy                      the id is an audit strategy id (all its batches) instead of a batch id
--severity <s>                     critical | high | medium | low
--dimension <d>                    limit categories to one dimension
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku audit-strategies calls`

audited calls behind a summary number: pick one of --severity, --below-80, --category, --var

```
cku audit-strategies calls [options] <id>

--by-strategy                      the id is an audit strategy id (all its batches) instead of a batch id
--severity <s>                     calls with issues of this severity: critical | high | medium | low
--below-80                         calls scoring below 80
--category <dimension:category>    calls in one issue category, as listed by `summary`
--var <name=value>                 calls where an extra audit variable has this value
--sort <s>                         for --below-80: recent | score | issues
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--page <n>                         page number
--page-size <n>                    page size
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku audit-strategies call`

one audited call in full (--json for all issues)

```
cku audit-strategies call [options] <id> <callId>

--by-strategy                      the id is an audit strategy id (all its batches) instead of a batch id
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--json                             raw JSON
--file <path>                      save JSON to a file
```
