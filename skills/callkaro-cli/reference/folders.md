# `cku folders`

manage agent folders (dashboard session)

### `cku folders list`

list folders with agent counts

```
cku folders list [options]

--json                             raw JSON
```

### `cku folders create`

create a folder

```
cku folders create [options] <name>

--json                             raw JSON
```

### `cku folders rename`

rename a folder

```
cku folders rename [options] <folderId> <name>

--json                             raw JSON
```

### `cku folders delete`

delete a folder

```
cku folders delete [options] <folderId>

--yes                              skip the confirmation
--json                             raw JSON
```

### `cku folders move`

move agents into a folder

```
cku folders move [options] <folderId>

--agents <ids>                     comma-separated agent ids
--json                             raw JSON
```
