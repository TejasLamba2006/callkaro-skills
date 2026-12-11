# `cku outbound-strategies`

Outbound phone number strategies: agents dial from an ordered list of your numbers with working hours and daily caps

### `cku outbound-strategies list`

list strategies with their numbers and agents

```
cku outbound-strategies list [options]

--json                             raw JSON
```

### `cku outbound-strategies get`

show a strategy and each number's hours, days and daily cap

```
cku outbound-strategies get [options] <strategyId>

--json                             raw JSON
--file <path>                      save name/endOfStack/numbers as JSON, ready to edit and pass back with `update --set @file`
```

### `cku outbound-strategies create`

create a strategy (new numbers default to all day, every day, no cap)

```
cku outbound-strategies create [options]

--name <name>                      strategy name (max 80 characters)
--numbers <list>                   comma-separated phone number ids or numbers, in dialling order (1-10); numbers already in the strategy keep their settings
--end-of-stack <mode>              after every number has called the lead: loop (from the top), last (keep the last number), least (fewest calls today)
--hours <range>                    every number: all-day or HH:mm-HH:mm in IST (from later than to = overnight)
--days <days>                      every number: e.g. mon-fri, mon,wed,fri, weekends, all
--daily-cap <n>                    every number: max calls per number per day, or none
--set <json>                       JSON (or @file.json) with name, endOfStack, numbers: [{ phoneNumber, allDay, from, to, days (0 = Monday), dailyCap }]
```

### `cku outbound-strategies update`

change a strategy (fields you do not pass keep their saved values)

```
cku outbound-strategies update [options] <strategyId>

--name <name>                      strategy name (max 80 characters)
--numbers <list>                   comma-separated phone number ids or numbers, in dialling order (1-10); numbers already in the strategy keep their settings
--end-of-stack <mode>              after every number has called the lead: loop (from the top), last (keep the last number), least (fewest calls today)
--hours <range>                    every number: all-day or HH:mm-HH:mm in IST (from later than to = overnight)
--days <days>                      every number: e.g. mon-fri, mon,wed,fri, weekends, all
--daily-cap <n>                    every number: max calls per number per day, or none
--set <json>                       JSON (or @file.json) with name, endOfStack, numbers: [{ phoneNumber, allDay, from, to, days (0 = Monday), dailyCap }]
```

### `cku outbound-strategies delete`

delete a strategy (its agents go back to the super strategy or their outbound number; the super strategy itself can't be deleted)

```
cku outbound-strategies delete [options] <strategyId>

--yes                              skip confirmation
```

### `cku outbound-strategies assign`

choose which agents call from this strategy

```
cku outbound-strategies assign [options] <strategyId>

--agents <ids>                     comma-separated agent ids: exactly these agents (others on it are taken off)
--add <ids>                        add agents, keeping the ones already on it
--remove <ids>                     take agents off it
```

### `cku outbound-strategies super`

show, set or clear the super strategy: the one every agent without its own strategy (and every new agent) calls with

```
cku outbound-strategies super [options] [strategyId]

--clear                            remove the super strategy (those agents call from their outbound number)
--yes                              skip the confirmation when replacing the current super strategy
```
