# `cku dashboard`

sign in to the CallKaro web dashboard (a different credential from the ck_ token)

### `cku dashboard login`

sign in with email + password, exactly as the login form does

```
cku dashboard login [options]

--email <email>                    skip the email prompt
--no-save-password                 don't keep the password (the session then lapses after 24h)
```

### `cku dashboard whoami`

prove the stored dashboard token still works

```
cku dashboard whoami [options]

--json                             output raw JSON
```

### `cku dashboard probe`

GET a set of dashboard routes and print status + shape (read-only)

```
cku dashboard probe [options]
```

### `cku dashboard logout`

forget the dashboard session (the ck_ token is kept)

```
cku dashboard logout [options]

--yes                              skip the confirmation
```

### `cku dashboard api`

call any dashboard route with the stored session (the token never leaves the CLI)

```
cku dashboard api [options] <method> <path>

--body <json|@file>                JSON request body
--query <k=v...>                   query parameter, repeatable
```
