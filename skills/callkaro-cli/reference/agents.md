# `cku agents`

manage voice agents

### `cku agents demo-link`

a shareable demo link: anyone with it can talk to the agent in the browser (a test call on your account)

```
cku agents demo-link [options] <agentId>

--versions <id>                    pin the link to this version (first id used if a list)
--var <name=value>                 prefill a call variable (repeatable)
--long                             print the long link (every variable in the URL) instead of a short one
--json                             output JSON
```

### `cku agents list`

list all your agents

```
cku agents list [options]

--json                             output raw JSON
--file <path>                      save the agent list as JSON to a file
```

### `cku agents get`

show one agent and list its versions

```
cku agents get [options] <agentId>

--versions <id>                    version id to load (first id used if a list)
--json                             output raw JSON
--file <path>                      save the agent detail as JSON to a file
```

### `cku agents chat`

text-chat with an agent, no phone call (custom in-call functions RUN FOR REAL)

```
cku agents chat [options] <agentId>

--versions <id>                    version to talk to (default: the published one)
--metadata <json|@file>            call metadata as a JSON object
--var <k=v>                        call metadata variable (repeatable) (default: [])
--say <text>                       user turn, repeatable, run in order; no terminal needed (default: [])
--history <json|@file>             replay a saved conversation (the output of --json) before --say
--save <file>                      write the conversation to a file at the end (readable by --history)
--show-prompt                      print the rendered system prompt once (checks metadata substitution)
--json                             print only the final conversation as JSON
```

### `cku agents versions`

list an agent's versions (name, id, language, prompt type, active)

```
cku agents versions [options] <agentId>

--json                             output raw JSON
--file <path>                      save the version list as JSON to a file
```

### `cku agents export`

export agent version(s) as JSON (asks which versions)

```
cku agents export [options] <agentId>

--versions <ids>                   comma-separated version IDs (skips the picker)
--file <path>                      output file path (default: <agent>-<timestamp>.json)
```

### `cku agents import`

create an agent from an exported JSON file

```
cku agents import [options] <filepath>

--dry-run                          validate the file without creating anything
```

### `cku agents create`

create an agent from JSON (inline, @file, --file, or stdin)

```
cku agents create [options] [json]

--file <path>                      read the agent JSON from a file (quote-proof)
```

### `cku agents update`

update fields via --set '{json}'; version fields need --versions

```
cku agents update [options] <agentId>

--set <json>                       JSON object of fields (or @file.json), e.g. '{"name":"x","temperature":5}'
--versions <id>                    target a specific version (needed for version-level fields)
--commit <msg>                     commit message for the version change
--replace-functions                replace the whole functions list instead of merging by name (default merges; omitted functions are kept)
--dry-run                          show which fields would change, without saving
--yes                              allow an update that changes more than 8 fields
--json                             output the raw updated-agent response
```

### `cku agents memory`

show or change call memory (x_call_history for functions); no flags = show

```
cku agents memory [options] <agentId>

--versions <id>                    version id (required)
--enable                           turn call memory on
--disable                          turn call memory off
--max-calls <n>                    earlier calls to load, -1 (all, up to 200) to 200
--days <n>                         only calls from the last n days, 0 = no limit
--only-connected                   only calls that connected
--all-calls                        include calls that did not connect
--with-transcript                  include transcripts (large)
--without-transcript               leave transcripts out
--agents <scope>                   self | all | <agentId,agentId,...> - whose calls to read
--commit <msg>                     commit message for the version change
--json                             output the raw agentMemory object
```

### `cku agents voice-rotation`

show or change voice rotation on retry; no flags = show

```
cku agents voice-rotation [options] <agentId>

--versions <id>                    version id (required)
--enable                           turn rotation on
--disable                          turn rotation off
--trigger <mode>                   instant_hangup | custom
--status <status>                  custom trigger: previous call connected | not_connected
--condition <expr>                 custom trigger condition source[.field]:operator[:value] (repeatable)
--clear-conditions                 remove all conditions
--voices <@file.json>              JSON array of retry voice configurations (max 5)
--on-exhausted <mode>              last | primary | cycle
--commit <msg>                     commit message for the version change
--json                             output the raw agentMemory object
```

### `cku agents set-inbound`

add/remove an agent's inbound phone number

```
cku agents set-inbound [options] <agentId>

--number <id>                      phone number id
--remove                           remove instead of add
```

### `cku agents set-outbound`

set/clear an agent's outbound phone number

```
cku agents set-outbound [options] <agentId>

--number <id>                      phone number id
--clear                            clear the outbound number
```

### `cku agents set-outbound-strategy`

set/clear an agent's outbound phone number strategy (see `cku outbound-strategies`)

```
cku agents set-outbound-strategy [options] <agentId>

--strategy <id>                    strategy id
--clear                            clear the strategy (calls use the outbound number)
```

### `cku agents set-whatsapp-inbound`

set/clear an agent's WhatsApp inbound number

```
cku agents set-whatsapp-inbound [options] <agentId>

--number <id>                      WhatsApp phone number id (see `cku whatsapp list`)
--clear                            clear the inbound number
```

### `cku agents set-whatsapp-outbound`

set/clear an agent's WhatsApp outbound number

```
cku agents set-whatsapp-outbound [options] <agentId>

--number <id>                      WhatsApp phone number id (see `cku whatsapp list`)
--clear                            clear the outbound number
```

### `cku agents set-languages`

set switchable languages on several versions at once (dashboard session)

```
cku agents set-languages [options] <agentId>

--languages <csv>                  language codes, e.g. en,hi
--versions <ids>                   comma-separated version ids
--json                             raw JSON
```

### `cku agents postcall-info`

post-call variables and drop-off reasons (dashboard session)

```
cku agents postcall-info [options] <agentId>

--json                             raw JSON
```

### `cku agents clone-version`

clone a version with a required target prompt mode and language

```
cku agents clone-version [options] <agentId>

--versions <id>                    source version id
--name <name>                      name for the new version
--prompt-type <type>               target prompt type: 0, 1, 2, or 3
--language <code>                  target language: en, hi, kn, ta, te, mr, gu, bn, or ml
--set <json>                       optional voice, transcriber, or silence-language overrides (or @file.json)
--json                             output the raw cloned-version response
```

### `cku agents publish`

publish a version

```
cku agents publish [options] <agentId>

--versions <id>                    version id to publish
```

### `cku agents toggle-active`

activate/deactivate a version

```
cku agents toggle-active [options] <agentId>

--versions <id>                    version id to toggle
```

### `cku agents ab`

enable/disable A/B testing with version ratios

```
cku agents ab [options] <agentId>

--versions <spec>                  weighted versions, e.g. "v1=60,v2=40" (ratios must sum to 100)
--disable                          turn off A/B testing
```

### `cku agents ab-advanced`

advanced A/B: rules (if/elseif/else on call metadata) or JavaScript route(context) → version or language

```
cku agents ab-advanced [options] <agentId>

--rules <json>                     rule chain as JSON array, or @rules.json
--js <code>                        JavaScript routing: async function route(context) {...}, or @route.js
--test                             dry-run the JavaScript routing (the --js code, or the saved code) without saving
--metadata <json>                  sample call metadata for --test, JSON object or @file.json
--mode <mode>                      switch routing to "rules" or "js", keeping what is saved
--show                             print the current routing (rules or code)
--disable                          turn off advanced A/B testing
--json                             raw JSON (with --show or --test)
```

### `cku agents commits`

list an agent's version commits, newest first

```
cku agents commits [options] <agentId>

--versions <id>                    only this version
--page <n>                         page number
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku agents commit`

show one commit (--json for its full saved state)

```
cku agents commit [options] <commitId>

--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku agents compare` (alias: diff)

diff two versions (default) or two commits (--commits)

```
cku agents compare [options] <agentId>

--a <id>                           first version id (or commit id with --commits)
--b <id>                           second version id (or commit id with --commits)
--commits                          treat --a/--b as commit ids
--field <name>                     show one changed field, A then B
--json                             raw JSON
--file <path>                      save JSON to a file
```

### `cku agents revert`

set a version back to a commit's saved state (records a new commit)

```
cku agents revert [options] <agentId> <commitId>

--yes                              skip confirmation
--json                             raw JSON
```

### `cku agents save-v2`

save a version with a commit message

```
cku agents save-v2 [options] <agentId>

--versions <v>                     version id
--set <json|@file>                 fields to save, JSON or @file
--message <msg>                    commit message
--json                             raw JSON
```

### `cku agents delete-version`

delete a version

```
cku agents delete-version [options] <agentId> <versionId>

--yes                              skip confirmation
--json                             raw JSON
```

### `cku agents duplicate`

duplicate an agent under a new name

```
cku agents duplicate [options] <agentId>

--name <name>                      name of the copy
--versions <ids>                   version ids to copy
--json                             raw JSON
```
