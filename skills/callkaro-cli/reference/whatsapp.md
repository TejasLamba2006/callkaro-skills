# `cku whatsapp`

manage WhatsApp numbers (from your linked Meta WhatsApp Business Account)

### `cku whatsapp list`

list WhatsApp numbers on your linked WhatsApp Business Account

```
cku whatsapp list [options]

--json                             raw JSON
```

### `cku whatsapp campaigns`

list WhatsApp campaigns with status and send counts (read-only)

```
cku whatsapp campaigns [options]

--status <s>                       scheduled | queued | sending | completed | failed | cancelled
--page <n>                         page number
--page-size <n>                    page size (max 100)
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku whatsapp campaign`

delivery, read, reply and link-click stats for one campaign

```
cku whatsapp campaign [options] <campaignId>

--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku whatsapp campaign-daily`

day-by-day sent / delivered / read / failed / replied / clicks for one campaign

```
cku whatsapp campaign-daily [options] <campaignId>

--days <n>                         last n days (1-90, default 7)
--start <YYYY-MM-DD>               range start
--end <YYYY-MM-DD>                 range end
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku whatsapp template-clicks`

link-click stats per template, or per recipient for one template

```
cku whatsapp template-clicks [options] [templateName]

--page <n>                         page number
--page-size <n>                    page size (max 100)
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku whatsapp templates`

list message templates with their Meta review status

```
cku whatsapp templates [options]

--status <s>                       APPROVED | PENDING | REJECTED ...
--json                             raw JSON
```

### `cku whatsapp template-create`

create a message template from a JSON spec: checks first (dry run), then saves

```
cku whatsapp template-create [options] <file>

--dry-run                          run the checks only; send nothing to Meta
--header-file <path>               sample image/video/document for an IMAGE, VIDEO or DOCUMENT header
--json                             output JSON
```

### `cku whatsapp template-edit`

change a template from a JSON spec (sends it back to Meta review)

```
cku whatsapp template-edit [options] <templateId> <file>

--dry-run                          run the checks only
--name <templateName>              needed when the edit adds tracked buttons
--yes                              skip confirmation
```

### `cku whatsapp template-delete`

delete a template

```
cku whatsapp template-delete [options] <templateId>

--name <templateName>              the template name (required)
--yes                              skip confirmation
```
