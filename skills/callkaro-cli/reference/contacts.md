# `cku contacts`

manage CRM contacts, attributes, imports, exports and assignment

### `cku contacts list`

list contacts (filters match the dashboard)

```
cku contacts list [options]

--search <text>                    match phone number or text
--channel <channel>                filter by channel
--attr <name=value>                attribute filter (repeatable) (default: [])
--last-message-state <state>       read | delivered | sent | failed | clicked | not_clicked
--created-from <YYYY-MM-DD>        created on/after (IST)
--created-to <YYYY-MM-DD>          created on/before (IST)
--updated-from <YYYY-MM-DD>        updated on/after (IST)
--updated-to <YYYY-MM-DD>          updated on/before (IST)
--page <n>                         page number
--page-size <n>                    page size (max 50)
--columns <a,b>                    attribute columns to show
--assigned-to-me                   only contacts whose conversations are assigned to you
--json                             output raw JSON
--file <path>                      save JSON to a file
```

### `cku contacts get`

show one contact and its attributes

```
cku contacts get [options] <phone>

--json                             output raw JSON
--file <path>                      save JSON to a file
```

### `cku contacts messages`

show a contact's chat messages, newest first

```
cku contacts messages [options] <phone>

--agent-phone-number <phone>       limit to one account phone number
--channel <channel>                limit to a channel, e.g. whatsapp, instagram or widget
--thread-id <id>                   limit to one Test Chat thread
--page <n>                         page number
--page-size <n>                    page size (max 50)
--json                             output raw JSON
--file <path>                      save JSON to a file
```

### `cku contacts create`

create a contact (or merge into an existing one)

```
cku contacts create [options] <phone>

--attr <name=value>                attribute value (repeatable) (default: [])
--channel <channel>                channel (repeatable) (default: [])
```

### `cku contacts update`

set or clear attribute values on a contact

```
cku contacts update [options] <phone>

--attr <name=value>                attribute value (repeatable) (default: [])
--clear <name>                     clear an attribute (repeatable) (default: [])
```

### `cku contacts delete`

delete a contact

```
cku contacts delete [options] <phone>

--yes                              skip confirmation
```

### `cku contacts upload`

import contacts from a CSV (needs a phone_number column; other columns must be defined attributes)

```
cku contacts upload [options] <csv>

--ignore-unknown                   drop columns that are not defined attributes instead of refusing
```

### `cku contacts export`

export contacts to CSV (same filters as list)

```
cku contacts export [options]

--search <text>                    match phone number or text
--channel <channel>                filter by channel
--attr <name=value>                attribute filter (repeatable) (default: [])
--last-message-state <state>       read | delivered | sent | failed | clicked | not_clicked
--created-from <YYYY-MM-DD>        created on/after (IST)
--created-to <YYYY-MM-DD>          created on/before (IST)
--updated-from <YYYY-MM-DD>        updated on/after (IST)
--updated-to <YYYY-MM-DD>          updated on/before (IST)
--fields <a,b>                     columns to include (base fields and/or attribute names)
--email <address>                  email the export instead of downloading (required above 5000 rows)
--file <path>                      write CSV to a file instead of stdout
```

### `cku contacts assign`

add contacts to a workflow (--workflow) or call them with a voice agent (--agent)

```
cku contacts assign [options]

--phones <a,b>                     specific phone numbers; otherwise the filters below select the set
--search <text>                    match phone number or text
--channel <channel>                filter by channel
--attr <name=value>                attribute filter (repeatable) (default: [])
--last-message-state <state>       read | delivered | sent | failed | clicked | not_clicked
--created-from <YYYY-MM-DD>        created on/after (IST)
--created-to <YYYY-MM-DD>          created on/before (IST)
--updated-from <YYYY-MM-DD>        updated on/after (IST)
--updated-to <YYYY-MM-DD>          updated on/before (IST)
--workflow <id>                    workflow to enroll into
--workflow-version <versionId>     enroll everyone into this version, skipping A/B testing (default: A/B testing picks per lead, else the live version)
--agent <id>                       voice agent to call with
--name <name>                      batch / enrollment name
--language <code>                  language (default en)
--at <ISO>                         start later at this time
--window <HH:MM-HH:MM>             daily trigger window
--retries <n>                      retries (voice agent only)
--gaps <m,m>                       minutes between retries (voice agent only)
--carry-over                       carry unfinished calls over to the next day
--priority <n>                     batch priority
--force                            workflow: restart contacts that are already running
--dry-run                          show who would be assigned and where; start nothing
--yes                              skip confirmation when assigning all contacts
```

### `cku contacts attributes`

manage the CRM attribute definitions contacts can hold

### `cku contacts attributes list`

list attribute definitions

```
cku contacts attributes list [options]

--json                             output raw JSON
--file <path>                      save JSON to a file
```

### `cku contacts attributes set`

create an attribute, or change only the given fields of an existing one

```
cku contacts attributes set [options] <name>

--type <type>                      string | description | enum | number | date | boolean | datetime | time | array | object
--label <text>                     display name
--description <text>               description
--options <a,b>                    allowed values (enum)
--manual-only                      AI/functions may not update it
--ai-updatable                     AI/functions may update it
--required                         make required
--optional                         make optional
--hidden                           hide on screen
--visible                          show on screen
--default-mode <mode>              drop | type_default | custom (value for imports that omit it)
--default-value <value>            default when mode is custom
```

### `cku contacts attributes delete`

delete an attribute definition (values on contacts are kept, hidden)

```
cku contacts attributes delete [options] <name>

--yes                              skip confirmation
```
