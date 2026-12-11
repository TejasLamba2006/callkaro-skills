# `cku dnd`

do-not-disturb list (needs `cku dashboard login`)

### `cku dnd list`

list DND numbers

```
cku dnd list [options]

--page <n>                         page
--limit <n>                        rows
--search <text>                    search
--since <date>                     from
--until <date>                     to
--json                             raw JSON
```

### `cku dnd add`

add a number

```
cku dnd add [options] <phone>

--json                             raw JSON
```

### `cku dnd update`

change a number

```
cku dnd update [options] <id> <phone>

--json                             raw JSON
```

### `cku dnd remove`

remove entries (comma-separated ids)

```
cku dnd remove [options] <ids>

--yes                              skip confirmation
--json                             raw JSON
```

### `cku dnd import`

bulk add numbers

```
cku dnd import [options]

--phones <csv>                     comma-separated numbers
--file <path>                      file with numbers (comma/newline list or JSON array)
--json                             raw JSON
```
