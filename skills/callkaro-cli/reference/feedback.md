# `cku feedback`

call feedback tickets (needs `cku dashboard login`)

### `cku feedback list`

list tickets

```
cku feedback list [options]

--status <status>                  ticket status (default processing)
--page <n>                         page
--json                             raw JSON
```

### `cku feedback create`

open a ticket about a call

```
cku feedback create [options]

--call <callId>                    call with the issue
--version <versionId>              agent version
--engineer <id>                    engineer to assign
--name <title>                     ticket title
--issue <text>                     what went wrong
--json                             raw JSON
```

### `cku feedback comment`

comment on a ticket

```
cku feedback comment [options] <id> <text>

--json                             raw JSON
```

### `cku feedback submit-review`

submit a ticket for review

```
cku feedback submit-review [options] <id>

--calls <urls>                     resolved call URLs, comma-separated
--version-url <url>                resolved version URL
--comment <text>                   comment
--json                             raw JSON
```

### `cku feedback reopen`

reopen a ticket

```
cku feedback reopen [options] <id>

--comment <text>                   why
--json                             raw JSON
```

### `cku feedback resolve`

resolve a ticket

```
cku feedback resolve [options] <id>

--comment <text>                   comment
--json                             raw JSON
```
