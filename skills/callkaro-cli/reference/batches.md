# `cku batches`

batch calls

### `cku batches create`

create a batch from a local CSV (uploads + starts dialing)

```
cku batches create [options]

--file <path>                      path to the CSV of leads
--name <name>                      batch name
--agent <id>                       agent id (omit if CSV has an x_agent_id column)
--language <lang>                  batch language
--funnel <list>                    funnel metric names, comma-separated
--workflow <id>                    workflow id
```

### `cku batches schedule`

schedule a batch for later (like the web Schedule flow)

```
cku batches schedule [options]

--file <path>                      path to the CSV of leads
--name <name>                      batch name
--at <datetime>                    when to dial (ISO, e.g. "2026-08-05T10:00:00+05:30"); rows may override via x_schedule_at
--agent <id>                       agent id (omit if CSV has an x_agent_id column)
--window <HH:MM-HH:MM>             daily calling window (default 00:00-23:59)
--retries <n>                      retries for unanswered numbers (default 0)
--gaps <mins>                      gap between retries, comma-separated minutes, e.g. 30,60
--carry-over                       carry unfinished calls to the next day
--priority <n>                     queue priority (default 0)
--language <lang>                  batch language
--funnel <list>                    funnel metric names, comma-separated
--workflow <id>                    workflow id
```

### `cku batches list`

list batches

```
cku batches list [options]

--limit <n>                        page size
--json                             raw JSON
```

### `cku batches get`

show one batch

```
cku batches get [options] <batchId>

--json                             raw JSON
```

### `cku batches status`

batch progress/distribution

```
cku batches status [options] <batchId>

--json                             raw JSON
```

### `cku batches send-next-try`

dial not-connected numbers (next try)

```
cku batches send-next-try [options] <batchId>

--max-try <n>                      max try count (default: batch's current tries)
```

### `cku batches send-untriggered`

dial never-triggered numbers

```
cku batches send-untriggered [options] <batchId>
```

### `cku batches download`

save receipts/triggered/untriggered/not-connected rows to a file

```
cku batches download [options] <batchId>

--type <type>                      receipts | triggered | untriggered | not-connected (default: "receipts")
--file <path>                      output file (default: batch-<id>-<type>.json)
```
