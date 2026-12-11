# `cku analytics`

analytics & performance

### `cku analytics overview`

overview metrics (mirrors the Analytics page filters)

```
cku analytics overview [options]

--agent <ids>                      agent id(s), comma-separated
--versions <ids>                   version id(s), comma-separated
--type <list>                      call type(s)
--voice-provider <name>            filter by voice provider
--llm-model <name>                 filter by LLM model
--connected <bool>                 connected only: true|false
--batch <bool>                     batch calls only: true|false
--start <date>                     start date (YYYY-MM-DD)
--end <date>                       end date (YYYY-MM-DD)
--json                             raw JSON
```

### `cku analytics performance`

per-agent performance

```
cku analytics performance [options]

--start <date>                     start date
--end <date>                       end date
--json                             raw JSON
```

### `cku analytics version`

per-version analytics for an agent

```
cku analytics version [options] <agentId>

--versions <ids>                   comma-separated final version ids
--initial-versions <ids>           comma-separated initial version ids (calls that started on these versions)
--cohort <view>                    leads = Lead View (count each lead once) instead of per-call
--start <date>                     start date
--end <date>                       end date
--json                             raw JSON
```

### `cku analytics failed-responses`

failed-response buckets (needs `cku dashboard login`)

```
cku analytics failed-responses [options]

--agent <ids>                      agent id(s), comma-separated
--start <YYYY-MM-DD>               start date
--end <YYYY-MM-DD>                 end date
--response <bucket>                drill into one bucket
--limit <n>                        rows
--json                             raw JSON
```

### `cku analytics functions`

function-call stats (needs `cku dashboard login`)

```
cku analytics functions [options]

--agent <ids>                      agent id(s), comma-separated
--start <YYYY-MM-DD>               start date
--end <YYYY-MM-DD>                 end date
--json                             raw JSON
```

### `cku analytics chat`

chat agent analytics (needs `cku dashboard login`)

```
cku analytics chat [options]

--agent <id>                       chat agent id
--start <YYYY-MM-DD>               start date
--end <YYYY-MM-DD>                 end date
--json                             raw JSON
```
