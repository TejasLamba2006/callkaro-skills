# `cku widgets` (alias: widget)

Embed widgets: put a chat or voice agent on a website or app

### `cku widgets list`

list your widgets

```
cku widgets list [options]

--json                             raw JSON
```

### `cku widgets get`

show a widget and its install code

```
cku widgets get [options] <widgetId>

--json                             raw JSON
--file <path>                      save the widget as JSON, ready to edit and pass back with `update --set @file`
```

### `cku widgets create`

create a widget and print its install code

```
cku widgets create [options]

--type <type>                      chat, omni or voice (fixed once created)
--agent <id>                       chat: a published Widget-channel chat agent; omni: a published AI chat agent (not flow); voice: a voice agent
--name <name>                      widget name in the dashboard
--bot-name <name>                  name visitors see
--greeting <text>                  first message
--primary-color <hex>              e.g. #0b5fff
--secondary-color <hex>            e.g. #00c853
--domains <hosts>                  comma-separated sites allowed to embed it, e.g. example.com,*.example.com (empty = any)
--logo-text <text>                 omni: text shown when there is no logo image
--set <json>                       JSON (or @file.json) for any other field, e.g. settings (omni), languages, dailyMinutes, maxCallSeconds (voice)
```

### `cku widgets update`

change a widget (only named fields change; settings merge onto the saved ones)

```
cku widgets update [options] <widgetId>

--status <status>                  active or paused
--agent <id>                       chat: a published Widget-channel chat agent; omni: a published AI chat agent (not flow); voice: a voice agent
--name <name>                      widget name in the dashboard
--bot-name <name>                  name visitors see
--greeting <text>                  first message
--primary-color <hex>              e.g. #0b5fff
--secondary-color <hex>            e.g. #00c853
--domains <hosts>                  comma-separated sites allowed to embed it, e.g. example.com,*.example.com (empty = any)
--logo-text <text>                 omni: text shown when there is no logo image
--set <json>                       JSON (or @file.json) for any other field, e.g. settings (omni), languages, dailyMinutes, maxCallSeconds (voice)
```

### `cku widgets delete`

delete a widget (it stops working everywhere it is embedded)

```
cku widgets delete [options] <widgetId>

--yes                              skip confirmation
```

### `cku widgets logo`

upload a logo (.png, .jpg, .webp or .svg, max 2MB)

```
cku widgets logo [options] <widgetId> <file>
```

### `cku widgets install`

print the script tag or app link

```
cku widgets install [options] <widgetId>

--json                             raw JSON
```
