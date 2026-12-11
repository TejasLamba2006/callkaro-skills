# `cku integrations`

third-party integrations (dashboard session)

### `cku integrations list`

list integrations

```
cku integrations list [options]

--json                             raw JSON
```

### `cku integrations create`

create an integration

```
cku integrations create [options]

--type <type>                      integration type
--set <json|@file>                 credentials JSON
--tag <tag>                        tag
--json                             raw JSON
```

### `cku integrations update`

update an integration

```
cku integrations update [options] <id>

--type <type>                      integration type
--set <json|@file>                 credentials JSON
--tag <tag>                        tag
--json                             raw JSON
```

### `cku integrations delete`

delete an integration

```
cku integrations delete [options] <id>

--yes                              skip the confirmation
--json                             raw JSON
```

### `cku integrations sip`

list SIP trunks

```
cku integrations sip [options]

--json                             raw JSON
```

### `cku integrations aisensy`

list AiSensy campaigns, or link an agent with --agent

```
cku integrations aisensy [options]

--agent <agentId>                  link this agent
--campaigns                        list campaigns (default)
--json                             raw JSON
```

### `cku integrations hubspot`

link HubSpot to an agent

```
cku integrations hubspot [options] <agentId>

--json                             raw JSON
```

### `cku integrations shopify`

save Shopify config

```
cku integrations shopify [options]

--set <json|@file>                 config JSON
--json                             raw JSON
```
