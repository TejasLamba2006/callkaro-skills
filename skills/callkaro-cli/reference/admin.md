# `cku admin`

the internal admin console: client accounts, analytics, and the console writes

### `cku admin login`

sign in to the internal admin console with Google (opens your browser)

```
cku admin login [options]

--email <email>                    account to file the session under, if the console does not return one
--no-save-refresh                  don't keep the Google refresh token (the session then lapses after 24h)
```

### `cku admin whoami`

prove the stored admin console session still works

```
cku admin whoami [options]

--json                             output raw JSON
```

### `cku admin logout`

forget the admin console session (the ck_ token is kept)

```
cku admin logout [options]

--yes                              skip the confirmation
```

### `cku admin clients`

list the client accounts assigned to this admin user

```
cku admin clients [options]

--json                             output raw JSON
```

### `cku admin client`

show one client account: plan, credits, concurrency, phone numbers

```
cku admin client [options] <clientId>

--json                             output raw JSON
```

### `cku admin coworkers`

list the coworkers assigned to a client account

```
cku admin coworkers [options] <clientId>

--json                             output raw JSON
```

### `cku admin impersonate`

mint a real ck_ token for a client account and store it, scoped to that client

```
cku admin impersonate [options] <clientId>

--yes                              skip the confirmation when the account already has a login
```

### `cku admin analytics`

call, minute and cost totals per client

```
cku admin analytics [options]

--client <id>                      scope to one client account id
--start <YYYY-MM-DD>               window start (default: one month ago)
--end <YYYY-MM-DD>                 window end (default: today)
--json                             output raw JSON
```

### `cku admin costs`

total and daily cost, broken down by subscription and category

```
cku admin costs [options]

--client <id>                      scope to one client account id
--start <YYYY-MM-DD>               window start (default: one month ago)
--end <YYYY-MM-DD>                 window end (default: today)
--json                             output raw JSON
```

### `cku admin recharges`

a client account's recharge history

```
cku admin recharges [options] <clientId>

--start <YYYY-MM-DD>               window start (default: one month ago)
--end <YYYY-MM-DD>                 window end (default: today)
--json                             output raw JSON
```

### `cku admin calls`

look up calls by phone number, lead id, buylead, call sid or call id

```
cku admin calls [options]

--phone <number>                   the number that was called
--lead-id <id>                     lead id
--buylead <id>                     buylead id
--call-sid <sid>                   call sid
--call-id <id>                     call id
--json                             output raw JSON
```

### `cku admin bots`

the bots (agent + client pairs) seen over a window

```
cku admin bots [options]

--start <YYYY-MM-DD>               window start (default: one month ago)
--end <YYYY-MM-DD>                 window end (default: today)
--json                             output raw JSON
```

### `cku admin sentry`

Sentry transactions over the last 24h

```
cku admin sentry [options]

--json                             output raw JSON
```

### `cku admin recharge`

add credits to a client account (real money — the console has no undo)

```
cku admin recharge [options] <clientId>

--amount <n>                       credits to add
--yes                              skip the confirmation
```

### `cku admin set`

change a client account's settings

```
cku admin set [options] <clientId>

--concurrency <n>                  set the concurrency limit
--yes                              skip the confirmation
```

### `cku admin pause`

pause a client account — no more calls dial out for it

```
cku admin pause [options] <clientId>

--yes                              skip the confirmation
```

### `cku admin resume`

resume a paused client account

```
cku admin resume [options] <clientId>

--yes                              skip the confirmation
```

### `cku admin clear`

clear a client account's whole call queue

```
cku admin clear [options] <clientId>

--yes                              skip the confirmation
```

### `cku admin agent`

pause, resume or clear one agent of a client account (action: pause, resume, clear)

```
cku admin agent [options] <action> <clientId> <agentId>

--yes                              skip the confirmation
```

### `cku admin numbers`

add or replace the phone numbers on several client accounts at once

```
cku admin numbers [options] <clientIds...>

--phone <n,n>                      phone numbers, comma separated
--mode <mode>                      add (keep existing) or replace (default) (default: "replace")
--yes                              skip the confirmation
```

### `cku admin voice-cache`

clear the console-wide voice cache

```
cku admin voice-cache [options]

--yes                              skip the confirmation
```

### `cku admin alerts`

Intadmin alerts: rules that watch a bot metric and mail FDEs on a breach

### `cku admin alerts list`

alert rules you can see

```
cku admin alerts list [options]

--json                             raw JSON
```

### `cku admin alerts get`

one rule

```
cku admin alerts get [options] <ruleId>

--json                             raw JSON
```

### `cku admin alerts summary`

firing now, rules active, last checker run (the What to Watch header)

```
cku admin alerts summary [options]

--json                             raw JSON
```

### `cku admin alerts history`

past and open incidents, newest first

```
cku admin alerts history [options]

--page <n>                         page (25 per page)
--json                             raw JSON
```

### `cku admin alerts clients`

client accounts a rule can watch

```
cku admin alerts clients [options]

--json                             raw JSON
```

### `cku admin alerts create`

create a rule (starts watching at once)

```
cku admin alerts create [options]

--name <name>                      rule name
--metric <metric>                  what to watch: slow_calls | avg_latency | functions_failed | function_failure_rate | apis_failed | api_failure_rate | connect_rate | conversion_rate | total_calls | credits_used | audited_calls | callflow_accuracy | function_accuracy | postcall_accuracy | unique_receipts | calls_per_receipt | ssl_expiry
--threshold <n>                    limit (above it fires; for rates/counts marked "below", under it fires)
--latency <sec>                    slow_calls only: a call is slow when its avg latency is above this
--window <min>                     rolling window: 15 | 30 | 60 | 360 | 1440
--min-calls <n>                    skip the check below this many calls in the window
--clients <ids>                    client account ids (see `cku admin alerts clients`)
--all-clients                      every client you can see
--bots <agentIds>                  agent ids to watch
--all-bots                         every bot of the chosen clients
--hours <HH:mm-HH:mm|all-day>      active hours, IST (required for total_calls, audited_calls, unique_receipts)
--emails <a,b>                     extra recipients
--client-fdes                      mail the client's FDEs (default)
--no-client-fdes                   don't mail the client's FDEs
--exclude <employeeIds>            FDEs to leave off the mail
--remind <hours>                   repeat the mail while firing: 0 | 1 | 2 | 4 | 8 | 24
--test-calls                       count test calls too (never for AI Auditor metrics)
--no-test-calls                    exclude test calls (default)
--set <json>                       rule JSON (or @file.json); flags apply on top
--yes                              skip the confirmation
--json                             raw JSON
```

### `cku admin alerts update`

change a rule (unchanged fields keep their saved values)

```
cku admin alerts update [options] <ruleId>

--name <name>                      rule name
--metric <metric>                  what to watch: slow_calls | avg_latency | functions_failed | function_failure_rate | apis_failed | api_failure_rate | connect_rate | conversion_rate | total_calls | credits_used | audited_calls | callflow_accuracy | function_accuracy | postcall_accuracy | unique_receipts | calls_per_receipt | ssl_expiry
--threshold <n>                    limit (above it fires; for rates/counts marked "below", under it fires)
--latency <sec>                    slow_calls only: a call is slow when its avg latency is above this
--window <min>                     rolling window: 15 | 30 | 60 | 360 | 1440
--min-calls <n>                    skip the check below this many calls in the window
--clients <ids>                    client account ids (see `cku admin alerts clients`)
--all-clients                      every client you can see
--bots <agentIds>                  agent ids to watch
--all-bots                         every bot of the chosen clients
--hours <HH:mm-HH:mm|all-day>      active hours, IST (required for total_calls, audited_calls, unique_receipts)
--emails <a,b>                     extra recipients
--client-fdes                      mail the client's FDEs (default)
--no-client-fdes                   don't mail the client's FDEs
--exclude <employeeIds>            FDEs to leave off the mail
--remind <hours>                   repeat the mail while firing: 0 | 1 | 2 | 4 | 8 | 24
--test-calls                       count test calls too (never for AI Auditor metrics)
--no-test-calls                    exclude test calls (default)
--set <json>                       rule JSON (or @file.json); flags apply on top
--yes                              skip the confirmation
--json                             raw JSON
```

### `cku admin alerts delete`

delete a rule (to pause it, use disable)

```
cku admin alerts delete [options] <ruleId>

--yes                              skip the confirmation
```

### `cku admin alerts enable`

turn a rule on

```
cku admin alerts enable [options] <ruleId>
```

### `cku admin alerts disable`

turn a rule off (kept, not deleted)

```
cku admin alerts disable [options] <ruleId>
```

### `cku admin alerts mute`

silence mails for a while

```
cku admin alerts mute [options] <ruleId>

--hours <n>                        how long (default 1; console offers 1, 4, 24)
--off                              unmute now
```

### `cku admin bot-failures`

failed LLM/TTS responses (or --api: failed external API calls) for a bot

```
cku admin bot-failures [options] <agentId>

--api                              show failed external API responses instead
--response <text>                  drill into one failed response: list its call ids
--endpoint <url>                   with --api --response: narrow to one endpoint
--version <id>                     limit to one agent version
--start <YYYY-MM-DD>               window start (default: a month ago)
--end <YYYY-MM-DD>                 window end (default: today)
--limit <n>                        max call ids with --response (default: "20")
--json                             raw JSON
```

### `cku admin client-agents`

list a client account's agents

```
cku admin client-agents [options] <clientId>

--json                             raw JSON
```

### `cku admin client-versions`

list an agent's versions via the console

```
cku admin client-versions [options] <agentId>

--json                             raw JSON
```

### `cku admin context`

FDE reference agent library & semantic search (fde-api.callkaro.ai)

### `cku admin context list`

list indexed reference versions

```
cku admin context list [options]

--search <text>                    filter by version id, use case, description or tags
--json                             raw JSON
```

### `cku admin context search`

semantic search over reference versions

```
cku admin context search [options] <query>

--top-k <n>                        max results (default: "3")
--min-score <n>                    minimum score (default: "0.5")
--json                             raw JSON
```

### `cku admin context add`

index a reference version

```
cku admin context add [options] <versionId>

--description <text>               what the agent does (required)
--use-case <text>                  use case label
--tags <csv>                       comma-separated tags
--set <json|@file>                 JSON with description/useCase/tags/metadata
--json                             raw JSON
```

### `cku admin context update`

update a reference version

```
cku admin context update [options] <versionId>

--description <text>               what the agent does (required)
--use-case <text>                  use case label
--tags <csv>                       comma-separated tags
--set <json|@file>                 JSON with description/useCase/tags/metadata
--json                             raw JSON
```

### `cku admin context remove`

remove a reference version from the index

```
cku admin context remove [options] <versionId>

--yes                              skip the confirmation
--json                             raw JSON
```

### `cku admin api`

call any admin route with the stored session (the token never leaves the CLI)

```
cku admin api [options] <method> <path>

--body <json|@file>                JSON request body
--query <k=v...>                   query parameter, repeatable
```
