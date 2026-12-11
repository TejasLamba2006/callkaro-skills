# `cku team`

team members and roles: who can access the account and what they can do. Official (/cli): permissions, list, add, update, remove, roles. Dashboard session: members, dashboard-roles, create-role, add-member, update-member, remove-member, set-webhook

### `cku team permissions`

list every permission with what it unlocks, the levels, and built-in roles

```
cku team permissions [options]

--json                             output raw JSON
```

### `cku team list`

list team members and their access

```
cku team list [options]

--json                             output raw JSON
```

### `cku team add`

add a team member

```
cku team add [options]

--name <name>                      member name
--email <email>                    member email
--role <role>                      a built-in or custom role (see `cku team roles list`)
--permissions <spec>               e.g. "agents=View,calls=Create" or @file.json
--password-stdin                   read the password from stdin
--without-password                 no password: the member uses "Forgot password"
```

### `cku team update`

change a member; send only what changes

```
cku team update [options] <id>

--name <name>                      
--email <email>                    
--role <role>                      replace permissions with a role's
--permissions <spec>               replace permissions, e.g. "agents=View" or @file.json
--grant <spec>                     add or change some permissions, keep the rest, e.g. "calls=Create"
--revoke <keys>                    remove permissions, e.g. "billing,webhook"
--set-password                     prompt for a new password
--password-stdin                   read the new password from stdin
```

### `cku team remove`

remove a team member

```
cku team remove [options] <id>

--yes                              skip confirmation
```

### `cku team roles`

custom roles (permission presets)

### `cku team roles list`

list built-in and custom roles

```
cku team roles list [options]

--json                             output raw JSON
```

### `cku team roles create`

create a custom role (cannot be edited afterwards)

```
cku team roles create [options]

--name <name>                      
--permissions <spec>               e.g. "agents=View,calls=Create" or @file.json
```

### `cku team members`

list members (dashboard session)

```
cku team members [options]

--json                             raw JSON
```

### `cku team dashboard-roles`

list roles via the dashboard session (official `roles list` is the /cli one)

```
cku team dashboard-roles [options]

--json                             raw JSON
```

### `cku team create-role`

create a role

```
cku team create-role [options] <name>

--permissions <csv>                comma-separated permissions
--json                             raw JSON
```

### `cku team add-member`

add a member

```
cku team add-member [options]

--name <name>                      name
--email <email>                    email
--password <pw>                    password
--permissions <csv>                comma-separated permissions
--json                             raw JSON
```

### `cku team update-member`

update a member

```
cku team update-member [options] <id>

--name <name>                      name
--email <email>                    email
--password <pw>                    password
--permissions <csv>                comma-separated permissions
--json                             raw JSON
```

### `cku team remove-member`

remove a member

```
cku team remove-member [options] <id>

--yes                              skip the confirmation
--json                             raw JSON
```

### `cku team set-webhook`

set the team webhook and/or call-analysis webhook

```
cku team set-webhook [options]

--url <url>                        team webhook URL
--analysis-url <url>               call analysis webhook URL
--headers <k:v,...>                webhook headers as Key:Value pairs
--events <csv>                     webhook events
--json                             raw JSON
```
