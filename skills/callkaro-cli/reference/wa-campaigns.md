# `cku wa-campaigns`

WhatsApp campaign export and bulk send (dashboard session)

### `cku wa-campaigns export`

export campaign contacts to CSV

```
cku wa-campaigns export [options] <id>

--fields <csv>                     export_fields
--include-chat                     include chat transcripts
--file <path>                      output file (default wa_campaign_<id>.csv)
```

### `cku wa-campaigns send`

send a bulk template message

```
cku wa-campaigns send [options]

--set <json|@file>                 request body
--json                             raw JSON
```
