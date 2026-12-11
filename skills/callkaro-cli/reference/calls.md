# `cku calls`

calls: place & history

### `cku calls make`

place a single outbound call (real, or --test)

```
cku calls make [options]

--agent <id>                       agent id to call with
--to <number>                      destination phone number
--var <k=v>                        call metadata variable (repeatable) (default: [])
--metadata <json>                  metadata as a JSON object
--versions <id>                    use a specific version
--commit <id>                      use a specific version commit
--test                             place a test call (is_test_call=true)
```

### `cku calls list`

list call history

```
cku calls list [options]

--type <list>                      call type(s): inbound,outbound,outbound-api,outbound-scheduled,outbound-test,agent-test
--agent <ids>                      agent id(s), comma-separated
--versions <ids>                   version id(s), comma-separated
--start <date>                     start date (YYYY-MM-DD)
--end <date>                       end date (YYYY-MM-DD)
--batch <bool>                     batch calls only: true|false
--hangup <list>                    hangup reason(s), comma-separated
--duration <list>                  duration bucket(s): 0,1-10,11-30,31-60,>60
--to <number>                      destination number
--converted <bool>                 conversion status: true|false
--lead <id>                        lead id
--buylead <value>                  buylead value
--postcall <name=bool>             boolean post-call variable, repeatable: dnc_requested=true (default: [])
--provider-type <list>             telephony provider(s), comma-separated: plivo,vobiz,...
--sid <callSid>                    provider call SID (ignores the date window)
--limit <n>                        page size (default 50)
--page <n>                         page number (default 1)
--json                             raw JSON (a bare array of calls)
--meta                             with --json, wrap as {calls, pagination} so scripts can see totalDocs
```

### `cku calls get`

show one call (with recording URL)

```
cku calls get [options] <callId>

--json                             raw JSON
```

### `cku calls logs`

run a shell-style query over a call's raw log (grep/awk/sed/cut/sort/uniq/head/tail/wc, piped). Default: grep -v _trace.py /call.log | tail -100. Example: cku calls logs <id> "grep -iE 'error|warning' /call.log"

```
cku calls logs [options] <callId> [query]
```

### `cku calls export`

export call history (same filters as the web export)

```
cku calls export [options]

--type <list>                      call type(s): inbound,outbound,outbound-api,outbound-scheduled,outbound-test,agent-test
--agent <ids>                      agent id(s), comma-separated
--versions <ids>                   version id(s), comma-separated
--start <date>                     start date (YYYY-MM-DD)
--end <date>                       end date (YYYY-MM-DD)
--batch <bool>                     batch calls only: true|false
--hangup <list>                    hangup reason(s), comma-separated
--duration <list>                  duration bucket(s): 0,1-10,11-30,31-60,>60
--to <number>                      destination number
--converted <bool>                 conversion status: true|false
--lead <id>                        lead id
--buylead <value>                  buylead value
--postcall <name=bool>             boolean post-call variable, repeatable: dnc_requested=true (default: [])
--provider-type <list>             telephony provider(s), comma-separated: plivo,vobiz,...
--sid <callSid>                    provider call SID (ignores the date window)
--fields <list>                    export_fields — comma-separated columns to include
--include-chat                     include full chat transcript in the export
--file <path>                      output file (default: calls-export-<ts>.csv)
--email <email>                    email the export instead (for large datasets)
```
