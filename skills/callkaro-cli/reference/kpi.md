# `cku kpi` (alias: kpi-manager)

KPI manager. Official (/cli, ck_ token): list, get, update, delete, history, rca-preview, rca-run, report ... Board (dashboard session, `cku dashboard login`): agents, tasks, create, move, board-history, report board-get ... 

### `cku kpi agents`

list the agents this account is scored on

```
cku kpi agents [options]

--json                             output raw JSON
```

### `cku kpi tasks`

pending tasks, filtered and paged

```
cku kpi tasks [options]

--limit <n>                        rows to show (default 25)
--severity <levels>                Very High | High | Medium | Low | Very Low | Negligible (comma = any of)
--column <cols>                    board column, comma = any of. action_items | in_progress | testing_ab | live_prod | done | rejected
--agent <value>                    agent id or name (case-insensitive substring)
--since <date>                     rcaDate on or after: YYYY-MM-DD, 7d, 30d, today, thisweek
--until <date>                     rcaDate on or before: same formats
--assigned <who>                   assignee name, or "none" for unassigned
--source <src>                     report source, e.g. nightly
--search <text>                    substring of cause, fix or agent
--has-comments                     only tasks that have comments
--with-calls                       only tasks with attached call ids
--json                             output every match as raw JSON (not paged)
```

### `cku kpi create`

add a card to the board

```
cku kpi create [options]

--cause <text>                     what went wrong — the one field the server requires
--fix <text>                       recommended fix
--description <text>               longer context for the card
--severity <level>                 Very High | High | Medium | Low | Very Low | Negligible
--column <col>                     start column (default action_items). One of: action_items | in_progress | testing_ab | live_prod | done | rejected
--impact <n>                       estimated impact, a percentage
--calls <ids>                      comma-separated call ids to attach
```

### `cku kpi move`

move a card to another column — this is also how you retire one

```
cku kpi move [options] <taskId> <column>

--json                             output raw JSON
```

### `cku kpi set`

set a card's description (the only field the board lets you edit)

```
cku kpi set [options] <taskId>

--description <text>               the new description
--json                             output raw JSON
```

### `cku kpi comment`

append a comment to a card

```
cku kpi comment [options] <taskId> <text>

--json                             output raw JSON
```

### `cku kpi assignees`

list the people a card can be assigned to

```
cku kpi assignees [options]

--json                             output raw JSON
```

### `cku kpi assign`

assign a card to a person, or to AI FDE

```
cku kpi assign [options] <taskId>

--to <who>                         team member id or name, or "ai_fde" (required unless --unassign)
--unassign                         unassign the card
--agent <id>                       agent to change (required for ai_fde)
--versions <ids>                   destination version ids (required for ai_fde)
--version-names <names>            display names for the version ids
--ab-split                         apply across the A/B split
--apply-to-published               also apply to the published version
--json                             output raw JSON
```

### `cku kpi target`

set an agent's KPI Manager target percentage

```
cku kpi target [options]

--agent <id>                       agent id (see `cku kpi agents`)
--value <n>                        the target, e.g. 25 for 25%
--rca-model <id>                   model used for RCA runs
--rca-prompt <text>                RCA prompt
--json                             output raw JSON
```

### `cku kpi config`

show or edit an agent's full KPI Manager config (all fields preserved on write)

```
cku kpi config [options] <agentId>

--set <json>                       JSON patch of top-level fields, or @file.json
--enable-rca                       turn nightly RCA on
--disable-rca                      turn nightly RCA off
--enable-report                    turn the auto report on
--disable-report                   turn the auto report off
--rca-model <id>                   RCA model
--rca-prompt <text>                RCA prompt
--json                             output raw JSON
```

### `cku kpi report`

KPI reports: official /cli (preview, export, list, get, save, rename, primary, delete, variables, deliveries, check-expression) and dashboard builder (schema, set, add-var, board-get ...)

### `cku kpi report schema`

print the report schema and variable reference

```
cku kpi report schema [options]
```

### `cku kpi report board-get`

show an agent's report config, from the dashboard board (official `report get` is the /cli one)

```
cku kpi report board-get [options] <agentId>

--json                             output raw JSON
```

### `cku kpi report set`

edit schedule, recipients, enable flag, or merge a JSON patch

```
cku kpi report set [options] <agentId>

--set <json>                       JSON merged into report_config (or @file.json)
--enable                           enable the auto report
--disable                          disable the auto report
--recipients <emails>              comma-separated emails (max 10); "" clears
--min-trigger <HH:mm>              earliest send time, IST
--max-trigger <HH:mm>              latest send time, IST (forced equal to min when interval >= 24)
--interval <hours>                 one of 1,2,3,4,6,8,12,24,48,72,168
--json                             output raw JSON
```

### `cku kpi report board-preview`

live-evaluate the report on the dashboard (nothing is sent; official `report preview` is the /cli one)

```
cku kpi report board-preview [options] <agentId>

--set <json>                       overlay JSON onto report_config
--interval <hours>                 override interval_hours
--json                             output raw JSON
```

### `cku kpi report board-export`

render the report to a PDF file via the dashboard (official `report export` is the /cli one)

```
cku kpi report board-export [options] <agentId>

--file <path>                      output path
--set <json>                       overlay JSON onto report_config
--interval <hours>                 override interval_hours
```

### `cku kpi report add-var`

add or replace a custom variable

```
cku kpi report add-var [options] <agentId>

--name <name>                      lowercase identifier
--expression <rule>                rule, e.g. "is_connected && post_call.x == 'YES'"
--conditions <json>                conditions JSON (or @file.json); makes mode "conditions"
--consider-for <list>              all and/or unique, comma-separated (default all)
--json                             output raw JSON
```

### `cku kpi report remove-var`

remove a custom variable and its chart refs

```
cku kpi report remove-var [options] <agentId> <name>

--json                             output raw JSON
```

### `cku kpi report add-element`

add a text, table or chart element to the canvas

```
cku kpi report add-element [options] <agentId>

--type <type>                      text | table | chart (or tiles | bar | line | pie | funnel)
--chart-type <type>                tiles | bar | line | pie | funnel | table (default tiles)
--title <text>                     chart title
--refs <refs>                      comma-separated variable refs, e.g. total_calls,custom:foo
--x-axis <dim>                     override x axis
--stack-by <dim>                   override stack/split dimension
--content <text>                   text content; ${total_calls} interpolates
--cells <json>                     table cells as JSON rows (or @file.json)
--rows <n>                         empty table rows (default 2)
--cols <n>                         empty table cols (default 2)
--x <px>                           left (default 40)
--y <px>                           top (default: below existing elements)
--w <px>                           width
--h <px>                           height
--json                             output raw JSON
```

### `cku kpi report remove-element`

remove a canvas element by id

```
cku kpi report remove-element [options] <agentId> <elementId>

--json                             output raw JSON
```

### `cku kpi report preview`

compute the saved report (or --set config) for a window

```
cku kpi report preview [options] <agentId>

--start <date>                     YYYY-MM-DD, IST (default: the latest scheduled window)
--end <date>                       YYYY-MM-DD, IST (default today)
--report <idOrName>                a saved report other than the primary one
--set <json>                       JSON (or @file.json) report_config to preview without saving
--json                             raw JSON
```

### `cku kpi report export`

save the report as a PDF

```
cku kpi report export [options] <agentId>

--start <date>                     YYYY-MM-DD, IST (default: the latest scheduled window)
--end <date>                       YYYY-MM-DD, IST (default today)
--report <idOrName>                a saved report other than the primary one
--set <json>                       JSON (or @file.json) report_config to export without saving
--file <path>                      output path (default: the server filename)
```

### `cku kpi report list`

saved reports; ★ marks the primary (emailed) one

```
cku kpi report list [options] <agentId>

--json                             raw JSON
```

### `cku kpi report get`

one report as JSON (default: the primary report)

```
cku kpi report get [options] <agentId>

--report <idOrName>                a saved report other than the primary one
--file <path>                      save it to a file, ready to edit and pass to `report save`
```

### `cku kpi report save`

create or replace a report from a JSON file; items without x/y/w are laid out for you

```
cku kpi report save [options] <agentId>

--file <path>                      report JSON: { name, elements, custom_variables, page_count, page_style }
--report <idOrName>                replace this saved report (default: the primary report)
--new <name>                       add a new report with this name
--name <name>                      rename the report being replaced
--primary                          make this the primary report (the one emailed on the schedule)
--force                            save even if the preview reports problems
--start <date>                     YYYY-MM-DD, IST: window for the pre-save preview
--end <date>                       YYYY-MM-DD, IST
```

### `cku kpi report rename`

rename a saved report

```
cku kpi report rename [options] <agentId>

--report <idOrName>                the report to rename
--name <name>                      new name (1-60 characters)
```

### `cku kpi report primary`

choose which report the schedule emails

```
cku kpi report primary [options] <agentId>

--report <idOrName>                the report to make primary
```

### `cku kpi report delete`

delete a saved report (not the primary one)

```
cku kpi report delete [options] <agentId>

--report <idOrName>                the report to delete
--yes                              skip confirmation
```

### `cku kpi report variables`

every variable, metric, data-source field and axis a report can use

```
cku kpi report variables [options] <agentId>

--version-id <versionId>           take post-call variables and metadata keys from this version (default: the published one)
--json                             raw JSON
```

### `cku kpi report deliveries`

last 30 scheduled report sends

```
cku kpi report deliveries [options] <agentId>

--json                             raw JSON
```

### `cku kpi report check-expression`

test a custom-variable expression against real calls

```
cku kpi report check-expression [options] <agentId> <expression>

--unique                           count unique numbers instead of all calls
--start <date>                     YYYY-MM-DD, IST
--end <date>                       YYYY-MM-DD, IST (default today)
--every <hours>                    without --start: look back this many hours (default 24)
--post-call <names>                the agent's post-call variable names, to flag unknown fields
--metadata <keys>                  the agent's call metadata keys, to flag unknown fields
--json                             raw JSON
```

### `cku kpi rca`

start an RCA run for one agent over a date range

```
cku kpi rca [options]

--agent <id>                       agent id — one at a time (see `cku kpi agents`)
--since <date>                     start: YYYY-MM-DD, 7d, 30d, today, thisweek
--until <date>                     end: same formats
--json                             output raw JSON
```

### `cku kpi show`

show one task in full, including its recommended fix

```
cku kpi show [options] <taskId>

--json                             output raw JSON
```

### `cku kpi board-history`

metric history for the given agents, from the dashboard board (official `history` is the /cli one)

```
cku kpi board-history [options]

--agents <ids>                     comma-separated agent ids (see `cku kpi agents`)
--since <date>                     start date
--until <date>                     end date
--json                             output raw JSON
```

### `cku kpi import`

import KPI cards from a JSON file

```
cku kpi import [options]

--file <path>                      JSON file
--json                             output raw JSON
```

### `cku kpi detach`

remove an attachment from a card

```
cku kpi detach [options] <taskId> <url>

--json                             output raw JSON
```

### `cku kpi rca-reports`

daywise RCA reports

```
cku kpi rca-reports [options]

--agent <id>                       agent id
--since <date>                     start date
--until <date>                     end date
--source <src>                     report source
--page <n>                         page number
--limit <n>                        rows per page
--json                             output raw JSON
```

### `cku kpi rca-timeline`

day-by-day RCA execution events

```
cku kpi rca-timeline [options] <agentId>

--since <date>                     start date
--until <date>                     end date
--json                             output raw JSON
```

### `cku kpi rca-pdf`

download one RCA report as PDF

```
cku kpi rca-pdf [options] <agentId> <rcaDate>

--manual                           the manual-run report
--file <path>                      output path
```

### `cku kpi rca-draft`

AI-draft the RCA prompt

```
cku kpi rca-draft [options] <agentId>

--prompt <text>                    what the RCA should focus on
--save                             save the draft to the agent KPI config
--json                             output raw JSON
```

### `cku kpi add-api-source`

add or replace an API data source

```
cku kpi add-api-source [options] <agentId>

--name <name>                      source name
--url <url>                        endpoint URL
--headers <json>                   headers JSON or @file
--params <json>                    parameters JSON or @file
--json                             output raw JSON
```

### `cku kpi add-python-source`

add or replace a Python data source

```
cku kpi add-python-source [options] <agentId>

--name <name>                      source name
--code <code|@file>                Python code, or @file
--params <json>                    parameters JSON or @file
--skip-verify                      skip the verification run
--json                             output raw JSON
```

### `cku kpi add-expr-source`

add or replace an expression data source

```
cku kpi add-expr-source [options] <agentId>

--name <name>                      source name
--expression <rule>                rule expression
--conditions <json>                conditions JSON or @file
--consider-for <all|unique>        count all calls or unique callers
--json                             output raw JSON
```

### `cku kpi remove-source`

remove a data source

```
cku kpi remove-source [options] <agentId> <name>

--json                             output raw JSON
```

### `cku kpi set-metric`

add or replace a metric

```
cku kpi set-metric [options] <agentId>

--name <name>                      metric name
--source <src>                     data source name
--value <val>                      value to match
--json                             output raw JSON
```

### `cku kpi remove-metric`

remove a metric

```
cku kpi remove-metric [options] <agentId> <name>

--json                             output raw JSON
```

### `cku kpi list`

agents that have KPI Manager set up

```
cku kpi list [options]

--json                             raw JSON
```

### `cku kpi get`

show an agent's KPI Manager config

```
cku kpi get [options] <agentId>

--json                             raw JSON
--file <path>                      save the config as JSON, ready to edit and pass back with `update --set @file`
```

### `cku kpi update`

change KPI Manager config (only the fields you pass change)

```
cku kpi update [options] <agentId>

--set <json>                       JSON (or @file.json) with api_endpoints/python_data_sources/expression_data_sources/kpi_metrics/rca_prompt/rca_model/report_config; each list replaces the saved list
--rca-prompt <text>                guidance for the RCA agent ("" clears it)
--rca-model <name>                 RCA model name ("" uses the default)
--auto-rca <on|off>                nightly RCA email when a metric misses its target
--auto-report <on|off>             scheduled KPI report email
--recipients <emails>              comma-separated KPI report recipients (max 10)
--report-window <HH:mm-HH:mm>      first and last report time of the day, IST
--report-every <hours>             gap between reports in hours; 24 or more must be whole days
```

### `cku kpi delete`

delete an agent's whole KPI Manager config

```
cku kpi delete [options] <agentId>

--yes                              skip confirmation
```

### `cku kpi history`

daily actual vs target for each KPI metric (comma-separated agent ids)

```
cku kpi history [options] <agentIds>

--start <date>                     YYYY-MM-DD (default 30 days ago)
--end <date>                       YYYY-MM-DD (default today)
--json                             raw JSON
```

### `cku kpi rca-preview`

show which calls the RCA prompt selects (read-only)

```
cku kpi rca-preview [options] <agentId>

--prompt <text>                    preview this prompt instead of the saved one
--model <name>                     model to compile the prompt with (default: the saved RCA model)
--lookback-days <n>                days of calls to count matches over
--json                             raw JSON
```

### `cku kpi rca-run`

run RCA now over a date range (uses credits)

```
cku kpi rca-run [options] <agentId>

--start <date>                     YYYY-MM-DD
--end <date>                       YYYY-MM-DD (default: same as --start)
--type <types>                     call types, comma-separated: inbound,outbound,outbound-api,outbound-scheduled
--hangup-reasons <codes>           comma-separated hangup reasons
--versions <ids>                   comma-separated version ids
--batch <true|false>               only batch calls (true) or only non-batch calls (false)
--duration <buckets>               comma-separated duration buckets, e.g. 1-10,31-60
--converted <true|false>           only converted or only not-converted calls
--lead-id <id>                     only this lead id
--set <json>                       JSON (or @file.json) with more filters, e.g. {"postcall_interested":"true"}
--yes                              skip confirmation
```
