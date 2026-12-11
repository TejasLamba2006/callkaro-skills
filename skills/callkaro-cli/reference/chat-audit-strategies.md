# `cku chat-audit-strategies` (alias: chat-audit)

AI Auditor strategies for WhatsApp chat agents

### `cku chat-audit-strategies list`

list chat audit strategies for a WhatsApp agent

```
cku chat-audit-strategies list [options] <agentId>

--json                             raw JSON
```

### `cku chat-audit-strategies get`

show one chat audit strategy

```
cku chat-audit-strategies get [options] <agentId> <strategyId>

--json                             raw JSON
```

### `cku chat-audit-strategies models`

list models chat audits may run on

```
cku chat-audit-strategies models [options] <agentId>

--json                             raw JSON
```

### `cku chat-audit-strategies create`

create a chat audit strategy

```
cku chat-audit-strategies create [options] <agentId>

--name <name>                      strategy name
--strategy <text>                  free-text audit instructions for the LLM auditor (required)
--active                           activate immediately (default: inactive)
--model <name>                     audit model, from `cku chat-audit models <agentId>`
--pct-per-day <n>                  percent of eligible conversations audited each day
--max-per-day <n>                  max conversations audited per day, 0 = no cap (set this or --pct-per-day)
--min-user-messages <n>            skip conversations with fewer customer messages (default 1)
--min-messages <n>                 skip conversations with fewer total messages (default 2)
--set <json|@file>                 JSON for audit_filters/extra_variables/llms; attribute names/values: `cku contacts attributes list`
--chatflow-summary <text>          how the conversation should go (stages, required actions, outcome); the auditor judges against this, not the published version
```

### `cku chat-audit-strategies update`

update a chat audit strategy (only named fields change)

```
cku chat-audit-strategies update [options] <agentId> <strategyId>

--name <name>                      strategy name
--strategy <text>                  free-text audit instructions for the LLM auditor
--active                           activate the strategy
--disable                          deactivate the strategy
--model <name>                     audit model, from `cku chat-audit models <agentId>`
--pct-per-day <n>                  percent of eligible conversations audited each day
--max-per-day <n>                  max conversations audited per day, 0 = no cap
--min-user-messages <n>            skip conversations with fewer customer messages
--min-messages <n>                 skip conversations with fewer total messages
--set <json|@file>                 JSON for audit_filters/extra_variables/llms; each replaces the stored value
--chatflow-summary <text>          how the conversation should go (stages, required actions, outcome); the auditor judges against this, not the published version
```

### `cku chat-audit-strategies batches` (alias: reports)

chat audit batches (results): strategy, agent, status, chats, average score

```
cku chat-audit-strategies batches [options]

--agent <id>                       only this chat agent (comma-separate several)
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--page <n>                         page number
--page-size <n>                    page size
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku chat-audit-strategies strategy-reports`

chat audit results rolled up per strategy

```
cku chat-audit-strategies strategy-reports [options]

--agent <id>                       only this chat agent (comma-separate several)
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--page <n>                         page number
--page-size <n>                    page size
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku chat-audit-strategies report`

score, severity and dimension breakdown for a chat audit batch (or a strategy with --by-strategy)

```
cku chat-audit-strategies report [options] <id>

--by-strategy                      the id is an audit strategy id (all its batches) instead of a batch id
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku chat-audit-strategies audits`

the conversation audits inside a batch (or a strategy with --by-strategy)

```
cku chat-audit-strategies audits [options] <id>

--by-strategy                      the id is an audit strategy id (all its batches) instead of a batch id
--status <s>                       filter by audit status
--sort <s>                         sort order
--from <YYYY-MM-DD>                from date
--to <YYYY-MM-DD>                  to date
--page <n>                         page number
--page-size <n>                    page size
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku chat-audit-strategies audit`

one conversation audit in full (--json for issues and the conversation)

```
cku chat-audit-strategies audit [options] <auditId>

--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku chat-audit-strategies delete`

delete a chat audit strategy

```
cku chat-audit-strategies delete [options] <strategyId>
```

### `cku chat-audit-strategies batch`

audit up to N conversations now (uses credits; only messages since each last audit)

```
cku chat-audit-strategies batch [options] <agentId> <strategyId>

--max <n>                          number of conversations to audit (1-500)
--phone <number>                   audit only this customer's number, with country code
--model <name>                     audit model for this batch only
--set <json|@file>                 JSON with filters/minUserMessages/minMessages
```
