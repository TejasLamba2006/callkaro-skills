# cku — flag reference

Generated from the CLI's own `--help` output. Do not hand-edit: regenerate with

```bash
node scripts/gen-cli-reference.js
```

Start at [SKILL.md](./SKILL.md) — it has the decision rules and the traps. This file is
the exhaustive flag list.

## Global

```
-v, --version   show version
-h, --help      show help
```

## `cku register`

```
Options:
  --google         sign up with Google in your browser (skips the picker)
  --email <email>  email address
  --name <name>    your name
```

## `cku login`

```
Options:
  --password          use the classic email + password prompt instead
  --email <email>     email address (with --password)
  --no-save-password  don't keep the password (the token then cannot be
                      renewed)
```

## `cku logout`

## `cku whoami`

```
Options:
  --json      output raw JSON
```

## `cku dashboard`

Subcommands: `login` `whoami` `probe` `logout` `api`

## `cku admin`

Subcommands: `login` `whoami` `logout` `clients` `client` `coworkers` `impersonate` `analytics` `costs` `recharges` `calls` `bots` `sentry` `recharge` `set` `pause` `resume` `clear` `agent` `numbers` `voice-cache` `alerts` `bot-failures` `client-agents` `client-versions` `context` `api`

## `cku models`

```
Options:
  --slot <name>  list one slot in full, e.g. agent, post-call, kpi-rca
  --json         output raw JSON

  Reads the account's live list (GET /cli/llms), the one `agents update` validates
  against. Use --slot for one slot in full:
    cku models --slot agent
```

## `cku kpi`

Subcommands: `agents` `tasks` `create` `move` `set` `comment` `assignees` `assign` `target` `config` `report` `rca` `show` `board-history` `import` `detach` `rca-reports` `rca-timeline` `rca-pdf` `rca-draft` `add-api-source` `add-python-source` `add-expr-source` `remove-source` `set-metric` `remove-metric` `list` `get` `update` `delete` `history` `rca-preview` `rca-run`

## `cku widgets`

Subcommands: `list` `get` `create` `update` `delete` `logo` `install`

## `cku outbound-strategies`

Subcommands: `list` `get` `create` `update` `delete` `assign` `super`

## `cku defaults`

```
Options:
  --type <t>       agent type: basic | advanced | multi_prompt | pathways
  --language <l>   language: en hi kn ta te mr gu bn ml
  --fields <keys>  comma-separated config keys to return (or "all"); without it
                   only key names are shown
  --json           raw JSON
```

## `cku analyzers`

Subcommands: `list` `show` `audit-reports` `audit-strategies` `batches` `batch-create` `batch-calls` `summary` `calls` `call`

## `cku config`

## `cku accounts`

Subcommands: `list` `use` `bind` `unbind` `status` `remove`

## `cku monitor`

Subcommands: `list` `use` `current` `clear`

## `cku update`

```
Options:
  --skip-skills  update the CLI only
```

## `cku secrets`

Subcommands: `list` `set` `remove` `rename`

## `cku kb`

Subcommands: `list` `create` `delete` `attach` `detach` `dashboard-list` `dashboard-delete`

## `cku team`

Subcommands: `permissions` `list` `add` `update` `remove` `roles` `members` `dashboard-roles` `create-role` `add-member` `update-member` `remove-member` `set-webhook`

## `cku workflows`

Subcommands: `schema` `list` `get` `create` `import` `update` `validate` `export` `duplicate` `delete` `leads` `lead` `run` `journey` `add-node` `set-node` `remove-node` `connect` `disconnect` `versions` `create-version` `publish` `delete-version` `ab` `ab-split` `ab-rules` `ab-js` `ab-test-js` `results`

## `cku contacts`

Subcommands: `list` `get` `messages` `create` `update` `delete` `upload` `export` `assign` `attributes`

## `cku agents`

Subcommands: `demo-link` `list` `get` `chat` `versions` `export` `import` `create` `update` `memory` `voice-rotation` `set-inbound` `set-outbound` `set-outbound-strategy` `set-whatsapp-inbound` `set-whatsapp-outbound` `set-languages` `postcall-info` `clone-version` `publish` `toggle-active` `ab` `ab-advanced` `commits` `commit` `compare` `revert` `save-v2` `delete-version` `duplicate`

## `cku chat-agents`

Subcommands: `test-link` `compare` `models` `templates` `template` `list` `get` `versions` `create` `update` `create-version` `publish` `delete-version` `import-versions` `import` `commits` `commit` `revert`

## `cku skills`

Subcommands: `install` `update` `dir`

## `cku whatsapp`

Subcommands: `list` `campaigns` `campaign` `campaign-daily` `template-clicks` `templates` `template-create` `template-edit` `template-delete`

## `cku numbers`

Subcommands: `list` `catalog` `buy` `spam` `unspam` `release`

## `cku voices`

```
Options:
  --provider <p>                filter by an account-available provider
  --model <m>                   filter by voice model (e.g. sonic-3, bulbul:v3,
                                aura-2)
  --language <l>                filter by language (e.g. hi, en, hi-IN)
  --gender <g>                  provider-specific gender (e.g. female or
                                feminine)
  --query <text>                search provider voice names and descriptions
  --voice-id <id>               filter by provider-native voice id
  --voice-name <name>           filter by provider-native voice name
  --style <style>               filter by voice style
  --locale <locale>             filter by provider locale
  --languages <list>            languages, comma-separated
  --accent <accent>             filter by accent
  --use-cases <list>            use cases, comma-separated
  --category <category>         filter by provider category
  --voice-type <type>           filter by voice ownership/type
  --high-quality                only high-quality voices
  --voice-ids <list>            voice ids, comma-separated
  --collection-id <id>          filter by collection id
  --sort <field>                provider sort field
  --sort-direction <direction>  sort direction: asc | desc
  --is-owner                    only voices owned by the account
  --include-archived            include archived voices
  --type <type>                 provider-specific voice type
  --project-id <id>             filter by project id
  --id <id>                     filter by provider-native id
  --limit <n>                   maximum voices to return
  --providers                   list providers and their models instead of
                                voices
  --fields                      show the voice_configuration keys a provider
                                takes (needs --provider)
  --json                        raw JSON
```

## `cku voice-preview`

```
Options:
  --text <text>           text to speak
  --agent <agentId>       read voice_configuration from this agent
  --versions <versionId>  version of --agent
  --set <json|@file>      voice_configuration JSON object
  --file <path>           output audio file (default: voice_preview.mp3)
```

## `cku folders`

Subcommands: `list` `create` `rename` `delete` `move`

## `cku inbox`

Subcommands: `list` `unread` `handoffs` `release` `contact` `clear` `deassign`

## `cku wa-campaigns`

Subcommands: `export` `send`

## `cku finetune`

Subcommands: `list` `buckets` `create-bucket` `jobs` `status` `start` `add-model` `cancel` `delete-record`

## `cku compliance`

Subcommands: `list` `create` `delete`

## `cku verified-numbers`

Subcommands: `list` `add` `verify` `delete`

## `cku integrations`

Subcommands: `list` `create` `update` `delete` `sip` `aisensy` `hubspot` `shopify`

## `cku transcribers`

```
Options:
  --provider <p>  filter: soniox | deepgram | sarvam | azure | elevenlabs |
                  groq | cartesia | gnani | callkaro
  --language <l>  filter by language (e.g. hi, en, hi-IN)
  --fields        show the transcriber keys a provider takes (needs --provider)
  --json          raw JSON
```

## `cku scheduled`

Subcommands: `list` `queued` `get`

## `cku calls`

Subcommands: `make` `list` `get` `logs` `export`

## `cku ongoing`

Subcommands: `status` `pause` `resume` `clear`

## `cku analytics`

Subcommands: `overview` `performance` `version` `failed-responses` `functions` `chat`

## `cku batches`

Subcommands: `create` `schedule` `list` `get` `status` `send-next-try` `send-untriggered` `download`

## `cku sim`

Subcommands: `tests` `create` `update` `models` `delete` `run` `runs` `results` `draft-from-call` `generate` `variables`

## `cku test`

Subcommands: `start` `say` `end` `run`

## `cku chat-sim`

Subcommands: `tests` `create` `update` `delete` `run` `runs` `results`

## `cku chat-audit-strategies`

Subcommands: `list` `get` `models` `create` `update` `batches` `strategy-reports` `report` `audits` `audit` `delete` `batch`

## `cku audit-strategies`

Subcommands: `list` `get` `filter-options` `models` `create` `update` `batches` `strategy-reports` `report` `summary` `calls` `call`

## `cku dnd`

Subcommands: `list` `add` `update` `remove` `import`

## `cku feedback`

Subcommands: `list` `create` `comment` `submit-review` `reopen` `resolve`

## `cku ai`

Subcommands: `function` `postcall` `audit-strategy` `callflow-summary` `workflow-code`
