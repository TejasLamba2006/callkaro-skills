# `cku inbox`

WhatsApp/voice inbox and human handoff (dashboard session)

### `cku inbox list`

list inbox threads

```
cku inbox list [options]

--page <n>                         page
--channel <c>                      channel filter
--search <q>                       search text
--number <agentPhone>              agent phone number
--since <date>                     from date
--until <date>                     to date
--json                             raw JSON
```

### `cku inbox unread`

contacts with unread messages

```
cku inbox unread [options]

--json                             raw JSON
```

### `cku inbox handoffs`

chats currently handed to a human

```
cku inbox handoffs [options]

--channel <c>                      channel filter
--json                             raw JSON
```

### `cku inbox release`

release a human handoff back to the agent

```
cku inbox release [options] <fromId>

--channel <c>                      channel of the handoff
--to-id <id>                       hand to this id instead
--json                             raw JSON
```

### `cku inbox contact`

message history for one contact

```
cku inbox contact [options] <phone>

--page <n>                         page
--limit <n>                        page size (default 25)
--number <agentPhone>              agent phone number
--channel <c>                      channel
--json                             raw JSON
```

### `cku inbox clear`

delete a contact's chat history

```
cku inbox clear [options] <phone>

--number <agentPhone>              agent phone number
--yes                              skip the confirmation
--json                             raw JSON
```

### `cku inbox deassign`

deassign a chat from its agent

```
cku inbox deassign [options] <phone>

--number <agentPhone>              agent phone number
--json                             raw JSON
```
