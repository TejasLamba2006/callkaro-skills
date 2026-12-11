# `cku secrets`

manage encrypted account secrets

### `cku secrets list`

list secret names and masked values

```
cku secrets list [options]

--json                             output raw JSON with masked values
```

### `cku secrets set`

create or replace a secret using a hidden prompt

```
cku secrets set [options] <name>

--stdin                            read the secret value from stdin
```

### `cku secrets remove`

remove a secret

```
cku secrets remove [options] <name>

--yes                              skip confirmation
```

### `cku secrets rename`

rename a secret without changing its value

```
cku secrets rename [options] <oldName> <newName>
```
