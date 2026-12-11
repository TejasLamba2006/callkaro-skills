# `cku monitor`

act on a client account assigned to you (official 5.0 `accounts`, renamed)

### `cku monitor list`

list client accounts assigned to you (* = monitored)

```
cku monitor list [options]

--json                             output raw JSON
```

### `cku monitor use`

enter monitoring mode: every command acts on that client account

```
cku monitor use [options] <accountId>
```

### `cku monitor current`

show the monitored account, if any

```
cku monitor current [options]

--json                             output raw JSON
```

### `cku monitor clear`

leave monitoring mode

```
cku monitor clear [options]
```
