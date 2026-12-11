# `cku scheduled`

scheduled calls, read-only (needs `cku dashboard login`)

### `cku scheduled list`

schedule records, newest first

```
cku scheduled list [options]

--page <n>                         page number (default 1)
--limit <n>                        page size (default 50)
--json                             raw JSON (a bare array)
```

### `cku scheduled queued`

jobs waiting in the queue: what will actually dial, soonest first

```
cku scheduled queued [options]

--json                             raw JSON (a bare array of queue jobs)
```

### `cku scheduled get`

one schedule record, its completed tries, and whether it is still queued

```
cku scheduled get [options] <id>

--json                             raw JSON
```
