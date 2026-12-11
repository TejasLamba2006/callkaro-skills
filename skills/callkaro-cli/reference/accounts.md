# `cku accounts`

manage multiple saved logins

### `cku accounts list`

list saved accounts (* = active)

```
cku accounts list [options]

--json                             output raw JSON
```

### `cku accounts use`

switch the global default account (shared — avoid for parallel agents)

```
cku accounts use [options] <email>
```

### `cku accounts bind`

pin an account to this folder via .cku.json (safe for parallel agents)

```
cku accounts bind [options] <email>

--global                           set the shared default instead of this folder
```

### `cku accounts unbind`

remove this folder's .cku.json binding

```
cku accounts unbind [options]
```

### `cku accounts status`

show which account is in effect and where it came from

```
cku accounts status [options]
```

### `cku accounts remove`

forget a saved login

```
cku accounts remove [options] <email>

--yes                              skip confirmation
```
