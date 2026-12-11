---
name: callkaro-cli
description: Operate CallKaro voice and chat agents, calls, numbers, batches, simulations and analytics through the cku command-line tool. Use for ANY CallKaro task done from a terminal or a script — listing or editing agents, publishing versions, A/B tests, placing calls or live test calls (cku test), reading call logs, managing phone numbers, batch campaigns, audits, or switching between accounts. Prefer this over raw REST when the CLI covers the job.
---

# CallKaro CLI (`cku`)

Terminal interface to CallKaro. One binary, two names in the wild:

- **`cku`** — the unofficial fork (`callkaro-cli-unofficial`). Install this.
- **`ck`** — the official CLI (`@callkaro-official/cli`).

They are **separate programs that share nothing**. Both are usually installed.
`cku` talks to the same backend and the same accounts, so all commands below
work identically on either — substitute `ck` for `cku` if that is what is
available. Check with `cku --version`.

Install (Node 18 or newer): `npm install --global callkaro-cli-unofficial` for
`cku`. The official one is `npm install --global @callkaro-official/cli` (or
`curl -fsSL https://cli.callkaro.ai/install.sh | bash`) and installs as both
`ck` and `callkaro`. Two differences when substituting: official `ck login`
asks for the account's credentials in the terminal where `cku login` opens a
browser, and `ck register` (create an account) has no `cku` counterpart.

## Before anything else

```bash
cku whoami          # am I logged in, and as whom?
cku config          # endpoints, account in use, where that choice came from
```

If not logged in: `cku login` (opens a browser; no password in the terminal).

A stored token that the server stops accepting is renewed by the CLI itself, so
a dead session is not automatically a dead end — see
[When the token stops working](#when-the-token-stops-working).

**Never invent ids.** Every id must come from a `list` call first. Ids are
24-character hex strings; the backend rejects anything else with
`Invalid id: not a valid id`.

**Prefer `--json` whenever you intend to parse the output.** Human tables are
for people; they are not a stable interface. `--json` prints a bare array or
object; where metadata matters it is opt-in (`cku calls list --json --meta` gives
`{calls, pagination}`, and `--page <n>` walks further pages). Piped output
carries no ANSI colour codes.

**Nothing here waits for a keypress without a terminal.** Destructive commands
need `--yes` when stdin is not a TTY, and commands that would otherwise prompt
fail at once naming the flags to pass. In a script, always pass them.

## Which account am I acting as?

This is the first thing to check when something looks wrong — acting on the
wrong account is the most damaging mistake available here.

```bash
cku accounts status
```

Reports the account in effect *and where the choice came from*:

| Source | Meaning |
|---|---|
| `CK_ACCOUNT` | set in the environment for this invocation |
| `.cku.json` | this folder is pinned to an account |
| global default | no folder binding — the shared fallback |

Resolution order:

```
CK_TOKEN  >  CK_ACCOUNT  >  ./.cku.json  >  ~/.config/callkaro-unofficial/active.json  >  none
```

### If you are working in a folder, bind it — do not switch globally

```bash
cku accounts bind <email>     # writes .cku.json here
cku accounts unbind           # remove it
```

`.cku.json` contains only the account slug, no token, so it is safe to commit.
A bound folder ignores the global default entirely.

**This matters when several agents run at once.** Two agents in two folders both
calling `cku accounts use <email>` will overwrite each other's selection, and
whichever wrote last silently takes effect — one bot then starts operating on
the other's account with no error. `cku accounts use` changes *global shared
state*; `bind` is per-folder and cannot collide. Use `bind` unless you
deliberately want the shared default to change.

`CK_ACCOUNT=<email> cku whoami` overrides for a single command — useful in
scripts, and the safest option when you cannot write to the folder.

## Acting on a client account (monitoring mode)

Some logins are assigned client accounts (official CLI 5.0). `cku monitor` is that feature; it is `monitor`, not `accounts`, because `cku accounts` manages saved logins.

```bash
cku monitor list            # client accounts assigned to you (* = monitored)
cku monitor use <accountId> # every later command acts on that client account, writes included
cku monitor current         # is it on, and from where
cku monitor clear           # back to your own account
```

`CK_ACCOUNT_ID=<id>` does the same for one process and wins over the stored choice. `cku login` and `cku logout` end monitoring. `cku whoami` and `cku config` show it when on. **Check `cku monitor current` before any write** if you did not set it yourself: it silently changes whose agents you are editing.

### Working on an account you are not a user in

If the client account you need is assigned to a *different* CallKaro user (your
own login was removed from it), there is no login of your own to make. The route
is the admin console's **"Login as this user"**, which the CLI exposes:

```bash
cku admin login                   # Google sign-in to the internal admin console (opens a browser)
cku admin clients                 # the client accounts you are assigned to
cku admin impersonate <accountId> # mint a real ck_ token for one of them
cku accounts use <client email>   # act on it
```

`cku admin impersonate` is the console's "Login as this user" in the terminal.
It stores the token under the **client's own email**, scoped to that client
account, and leaves your own account as the default:

```
$ cku admin impersonate 68e4e4da4a8835a2360e8aa6
✔ Impersonating Spinny Closure (closure@spinny.com).
  Use it:  cku accounts use closure@spinny.com
```

The token carries your admin identity, so it reaches no agents on its own —
`cku monitor` scopes it to the client, exactly as it does a normal login. And it
renews itself by impersonating again, so a client account reached this way does
not die like a hand-copied token would.

Behind the scenes the impersonation is four hops, not one: the console's
impersonation token is a dashboard JWT and is rejected by `/cli/*`; the CLI
completes the browser-approval exchange the web app's own login page performs,
which is what produces a real `ck_` token. You never see that.

The admin console is a **third credential**, separate from both the `ck_` token
and the dashboard session:

| | `cku login` | `cku dashboard login` | `cku admin login` |
|---|---|---|---|
| grants | `/cli/*` | `/auth/*`, `/v1/*`, `/v2/agents/` | `/monitor/*` |
| token | `ck_…` | dashboard JWT | `access_token_monitor` cookie |
| lifetime | until revoked | 24h | 24h |
| renews itself? | yes, if the password was stored | yes | yes, with the stored Google refresh token |

`cku admin` also covers the console's write routes, which the client-facing
`/cli/*` surface does not have:

```bash
cku admin recharge <id> --amount 10000   # real credits; the console has no undo
cku admin set <id> --concurrency 300
cku admin pause|resume|clear <id>
cku admin agent pause|resume|clear <id> <agentId>
cku admin numbers <ids...> --phone <n,n> [--mode add|replace]
```

Every write is confirmed, and needs `--yes` when there is no terminal.

**Model lists are per account.** One account's `agent` slot can hold 17 models where another holds 26. `cku models`, `cku transcribers` and `agents update` validation read the account in effect from `/cli/llms` and `/cli/transcribers` (cku 0.10.1+), so a login monitoring a client (`cku monitor use`, `CK_ACCOUNT_ID`, `cku admin impersonate`) sees that client's list with no extra sign-in.

**Function code goes through the dashboard, not `agents update`.** `cku agents update`
refuses some function code ("This code can't be saved"); the dashboard's version
save takes it. `cku admin impersonate` also stores a dashboard session for the
client, so no browser is needed:

```bash
CK_ACCOUNT=<client email> cku dashboard api PUT "/v2/agents/<agentId>?version=<versionId>" --body @put_body.json
```

Send only the fields you are changing plus `commitMessage` (the dashboard does the
same), then pull the version back and diff it. `/v2/agents/:id…` takes the cookie;
only the bare `/v2/agents/` list takes the bearer, and the CLI picks for you.
A success reply does not prove the field saved: `punctuations_to_remove` is accepted
and dropped; send that list as `substrings_to_remove` (`callkaro-voice-agents`).

**The per-client writes need a higher console role than FDE.** Reading a client
account is allowed; changing one — recharge, concurrency, pause, queue clear —
answers `Not Authorized!` on an FDE account. The console-wide routes
(`voice-cache clear`, `numbers bulk-update`) do work. The CLI says which case it
is, because the server words both the same way.

## When the token stops working

The `ck_` token is opaque and the server has **no refresh endpoint** — a token
that is revoked or expired leaves exactly one way back in: sign in again. That
is why `cku login --password` **stores the password** (plain text in the account
file, mode 0600 — the same exposure as the tokens beside it). On a 401 the CLI
signs in again silently, retries the request once with the new token, and
writes the new token to disk. One renewal covers every request in that command.

```bash
cku login --password --email you@example.com   # stores the password; renews itself
cku login --password --no-save-password         # opts out; a dead token then needs you
```

Without a stored password a rejected token fails with a message naming
`cku login`. `CK_TOKEN` is never renewed — the environment owns that
credential, and a 401 under `CK_TOKEN` means the token itself is wrong.
`cku logout` drops the stored password with the token, so a signed-out account
cannot sign itself back in.

Same shape as the dashboard session, different credential: `cku dashboard login`
keeps its password for the same reason, and `--no-save-password` opts out of
both.

`cku admin login` is **Google sign-in** (since cku 0.12.0): the console dropped
email and password. It opens a page on `localhost`, you pick your Google
account, and the CLI stores the console cookie plus a Google refresh token, so
the 24h session renews with no browser. `--no-save-refresh` opts out. It needs
a terminal and a browser; an agent cannot run it for the user, so ask them to.
A session saved by the old password login cannot renew: sign in once with
Google.

A token minted by `cku admin impersonate` has no password of its own, so it
renews by impersonating again — which needs the admin console session. If that
one is gone, re-run `cku admin login`; the client account recovers on its own
after that.

## Using the MCP instead

**Since cku 0.11.0 (official 5.7.0):** `kb` (index, attach, detach knowledge bases), `outbound-strategies`, `widgets`, `team` (members, roles, permissions on /cli), `whatsapp templates` and `template-create|edit|delete`, `agents demo-link`, `agents set-outbound-strategy`, `chat-agents test-link`, workflow `versions|create-version|publish|delete-version|results|ab|ab-split|ab-rules|ab-js|ab-test-js` plus `--version-id`, `contacts assign --workflow-version`, `agents ab-advanced --js --test --metadata --mode`, and official KPI Manager commands under `kpi` (`list|get|update|delete|history|rca-preview|rca-run`, `report list|get|save|rename|primary|delete|variables|deliveries|check-expression|preview|export`). Renamed to avoid collisions: `kpi history` to `kpi board-history`; dashboard `kpi report get|preview|export` to `kpi report board-get|board-preview|board-export`; `knowledge list|delete` to `kb dashboard-list|dashboard-delete`; dashboard `team roles` to `team dashboard-roles`. Flags: `cku <group> --help` or `REFERENCE.md`.

**Since cku 0.12.0 (official 5.9.0):** `cku defaults` reads the platform's default config for new voice agents (Monitor > Default Config): no flags lists the type+language combinations that have one, `--type <basic|advanced|multi_prompt|pathways> --language <en|hi|...>` shows its key names, add `--fields a,b` (or `all`) for values. Read it before building an agent from scratch so you only override what differs. `cku outbound-strategies super [strategyId] [--clear] [--yes]` shows, sets or clears the **super strategy**: the one every agent without its own strategy, and every new agent, calls with. `list` marks it `(super)` and `--json` adds `isSuper`; deleting a strategy sends its agents to the super strategy, then their outbound number; the super strategy itself cannot be deleted. Setting a super strategy changes how live agents dial, so confirm with the user first.

**cku 0.11.1 behaviour to rely on.**
- **Commit messages.** Every version write carries a commit message: pass `--commit "<why, 10-500 chars>"` on `agents update`, `agents memory|voice-rotation` and `kb attach|detach`. A shorter message is refused before anything is sent, and with no `--commit` a generated one ("Update silence_wait via cku agents update") is used.
- **Misspelt keys.** `agents create|update` and `chat-agents create|update` print `warning: not agent fields, the backend ignores them: <key> (did you mean ...?)`. Treat that warning as a failed write and fix the key: the backend drops it silently. A chat agent's prompt is `chatAgentSystemPrompt`, not `systemPrompt`.
- **`kb detach`.** Detaching a KB that is not attached is an error. `kb delete` leaves the KB's settings on versions that used it, and prints the `kb detach` that clears them.
- **Confirmations.** Without a terminal, a confirmation with no `--yes` fails with exit 1. The official `ck` exits 0 without acting.

CallKaro also ships a remote MCP server. When it is connected, `callkaro-mcp` says which jobs belong to it and which stay here. Short version: the CLI for scripted work, dashboard routes and anything that edits `functions`, `voice_configuration` or other whole-object fields; the MCP for reference search and section-by-section inspection when designing agents. Install it with `node <callkaro-mcp skill>/scripts/setup-mcp.js`.

## Agents

```bash
cku agents list
cku agents get <agentId>
cku agents versions <agentId>
```

An agent has **agent-level** fields (name, phone numbers, which version is
published) and **version-level** fields (prompt, model, voice, temperature).
This distinction drives the most common error — see Updating below.

```bash
cku agents create --file agent.json          # quote-proof
cku agents create '{"name":"My Agent"}'      # inline
cku agents create @agent.json
cku agents create < agent.json
```

`versionName` defaults to `v1`. The backend fills in the rest.

### Updating — two rules that bite

```bash
cku agents update <agentId> --set '{"name":"New Name"}'
cku agents update <agentId> --set '{"temperature":5}' --versions <versionId>
```

**Rule 1: version-level fields need `--versions`.** Without it the CLI errors
and names the offending fields. Passing `--commit "<msg>"` on an agent-level
update attaches the message to the agent's current version automatically.

**Rule 2: wholesale objects are merged by `cku` and official `ck` 5.4.6+.** The backend replaces ten objects wholesale; `agentMemory` is now the 10th `REPLACE_WHOLESALE_KEYS` object. `cku` and official `ck` 5.4.6+ deep-merge them via `planUpdate`. Official `ck` 5.4.5 still replaces them, so send full objects there. `functions` remains `cku`-only merge-by-`name`, with `--replace-functions`; official `ck` still replaces that array wholesale. `cku` validates `voice_configuration`, `secondary_voice_configuration`, and `voice-rotation --voices` against live `GET /cli/voices/catalog`, and (cku 0.10.1+, official 5.4.8) `model`, `secondary_model`, `postcallmodel`, `transcriber` and `secondary_transcriber` against live `GET /cli/llms` and `GET /cli/transcribers`, allowing already-saved legacy values on that version.

`--dry-run` previews `changing` vs `unchanged` without saving. Unchanged fields are dropped before counting; more than 8 fields that actually change requires `--yes`, guarding against pasting full `agents get` output.

```bash
cku agents update <id> --set '{"voice_configuration":{"voice_speed":1.1}}' --dry-run
```

```bash
# correct on both CLIs — send the whole object
cku agents update <id> --set '{"voice_configuration":{
  "voice_provider":"Eleven Labs","voice_model":"eleven_flash_v2_5",
  "voice_id":"abc","voice_language":"en","voice_speed":1.1}}'
```

**Rule 3: `functions` is merged by `name` — on `cku` only.** The backend replaces
the whole `functions` array. Sending one function on the official `ck` deletes
every other function on that version and still prints "Agent Updated
Successfully". `cku` fetches the target version's functions first: a matching
`name` is replaced, a new `name` is appended, the rest are kept. Every entry
needs a `name`. To replace the list on purpose (including removing functions),
pass `--replace-functions`. With `ck`, always send the complete array.

```bash
cku agents update <id> --versions <v> --set @one-function.json        # merge
cku agents update <id> --versions <v> --set @all.json --replace-functions
```

Function source is validated by the backend, not the CLI. If it rejects
runtime-injected names (`logger`, `get_job_context`) or `?.`, the CLI cannot
bypass it.

Values are validated before sending: enum fields list their allowed values,
and a voice/transcriber model belonging to a *different* provider is rejected
locally. Both mistakes otherwise persist silently and only show up as a broken
call.

### Write-safety traps (field-observed)

Observed on live agents, mostly through the official CLI or the MCP. Where `cku` behaviour was not checked it says so; verify with `--dry-run` and a read-back.

- **Read back every write.** Fetch the version before (`cku agents get <id> --versions <v> --json`), write, fetch again, and deep-diff every top-level field, not only the ones you sent. Ignore `x_agent_id`: an export re-encrypts it on every call. Counts are not a check: a bad write kept `len(capabilities)` and `len(functions)` while node content reverted.
- **A partial `--set` can revert `capabilities`.** On a multi-capability (type 2 or 3) version, a settings-only patch that omitted `capabilities` reverted the whole array, node prompts, pre-call functions and per-node `llms.primary_model` included, to an older snapshot. Server-side cause unconfirmed; seen on the official CLI, not reproduced on `cku`. Send the full current `capabilities` and `functions` arrays on type 2 and 3. On type 0 omit `capabilities`.
- **Whole objects are whole.** `preFormatVariables`, `voice_configuration`, `transcriber` and `customPronunciations` are replaced by the backend. A partial object erases the rest unless `cku` merged it (Rule 2). To change one post-call variable, send the whole `postcall` array with that one item changed and diff the array item by item. Search the other variables' descriptions for the changed name first; they may depend on it.
- **No lock, so a stale write clobbers.** `--set` replaces each given field with no version check, and other sessions or the dashboard edit the same version between your writes. In one case a write built from an hour-old snapshot reverted the other writer's prompt while their snippets survived, so snippets and prompt contradicted each other. The platform documents optional `original*` fields that return a 409 with `conflicts[]`; whether `cku` sends them is unverified. Build patches as exact-match string substitutions on the fresh copy with a count assertion, so drift fails loudly. If someone edited in the dashboard, diff the live export against your baseline before resuming. The other session's own record is the only source of what it sent.
- **A dashboard form opened before your write can save its old values over it.** Do dashboard-only changes (a model set there, say) first, reload, then write with `cku`.
- **Account check.** A 404 for a real agent, an empty list, or a 403 on write is a wrong account until proved otherwise (`cku accounts status`, `cku monitor current`). Do not retry. The MCP is signed in separately from `cku` (`callkaro-mcp`): `cku logout` and `cku login` change only the CLI. With the MCP on another account, `get_chat_agent` 404s for a real agent, `list_chat_agents` comes back empty, `clone_agent_version` answers `Permission denied (HTTP 403): Not authorized to update this agent`, and `query_call_logs` 404s on call ids the CLI can see.
- **`Agent configuration validation failed` names no field.** Bisect: push `{"systemprompt": ...}` alone, then add fields back. A rejected write changes nothing, but every accepted probe is a real commit, so bisecting leaves partial commits; note which holds the real state. Causes seen:

| Cause | Detail |
|---|---|
| `"capabilities": []` on a type-0 version | also rejected when sent in the same `--set` as the prompt |
| `functions` and `capabilities` sent with `systemprompt` on type 0 | `systemprompt` alone succeeded |
| `transcriber.keywords` over 2,000 entries (Soniox) | 2,000 accepted, 2,001 rejected; counts entries, not length; the validator caps it even where the provider account does not |
| `transcriber.keywords` over 20 entries | seen once, provider not recorded; check the provider before assuming either cap |
| `transcriber_text_context` over about 11.5k characters | 11,479 accepted, 11,980 rejected |

  No tight cap was found on `transcriber_general_context` (25 pairs with one 7.6k-character value passed). Capability `llms` values such as `gemini-2.5-flash` and `gpt-5.4-mini` were accepted.
- **Cloning can rewrite voice and transcriber.** The MCP `clone_agent_version` inferred voice and transcriber from the prompt instead of copying them: voice stability and style shifted, a `eleven_v3_conversational` voice came back as `eleven_flash_v2_5`, a mostly-Telugu prompt got its voice swapped to a Sarvam voice, and `transcriber_language` and `transcriber_general_context` gained entries. Not checked for `cku agents clone-version` (its `--set` can override these fields). Deep-diff every field of a clone against its source before the first patch and restore `voice_configuration`, `secondary_voice_configuration` and `transcriber` from the source. Take content from the agent you are editing; sibling copies are not byte-identical.
- **A clone may go live.** One clone made with `--language` became the published version for that language 69 seconds later and took live calls (official CLI build, not checked on `cku`). A dashboard Duplicate of the same kind of version left `publishedVersionId` unchanged. Read `publishedVersionId` and `publishedVersionsByLanguage` from a fresh `cku agents get` right after any clone, and say so if the clone is live. Never take "which version is live" from a hand-kept profile file.
- **Create versus import.** `cku agents import` takes export output; editing the body of an export while keeping its `x_agent_id` round-tripped with zero drift. A hand-written spec goes to `cku agents create --file` (one flat object, only `name` required). Feeding `import` a spec wrapped in an envelope (`{"agent": {...}}`) produced an error listing about 45 fields as missing, including advanced-mode fields a type-0 agent does not need: the validator read the wrapper. Unwrap, then fill only what the prompt type needs. Never treat that list as a to-do list. Verify an import by exporting the new agent back and diffing.
- **Changing the model.** An older official CLI build rejected `callkaro/arjuna-2.5` against a stale allow-list while the live list had it. `cku` validates `model` against the live `GET /cli/llms` (above), so use `cku models --slot agent`. If a model write goes through the MCP `update_agent`, it appended a language suffix to the agent's name from a payload of only `{model, commitMessage}`, and its oversized response hid it. Diff the name afterwards and restore with an agent-level `cku agents update <id> --set '{"name":"..."}'`. Behaviour shifts on prompts tuned for the old model, so re-test after any swap.
- **Commit history.** Older official CLI builds stored `--commit` messages but could not read them back. `cku agents commits` and `commit` read them (needs `cku login`). If you cannot read history, say a counter is a guess. To date when a line entered a prompt, export every version and grep.
- **Read-side limits.** `cku calls list` returns at most 100 per page: use `--page` with `--meta`, and `--start` and `--end` together (on an older CLI, with neither a short default window applied, so a "total" was wrong). The `--start`/`--end` filter was seen to ignore time of day, so a day slice held a few calls from adjacent UTC dates (observed on an older CLI, unverified on `cku`); treat day files as approximate and quote a slice that returns exactly the cap as "at least N". The record's `time` is IST and `createdAt` is UTC: pick one for per-day tables and say so. `cku analytics` daily `connected_percentage` is lead-level (unique connected over unique receipts), not call-level; do not compare it with call counts. An export may omit `switchableLanguages` while it is set and firing (`callkaro-voice-agents`). One older voice listing covered Azure, Eleven Labs and Cartesia only and could not list Sarvam voice ids: check `cku voices --providers`, never invent an id, copy one from an existing verified version.

### Call memory and voice rotation

Both features live in version-level `agentMemory`:

```bash
cku agents memory <agentId> --versions <vid> [--enable|--disable] [--max-calls <n>] [--days <n>] [--only-connected|--all-calls] [--agents self|all|<id,id>] [--with-transcript|--without-transcript]
cku agents memory <agentId> --versions <vid> --enable --max-calls 5 --days 30
cku agents voice-rotation <agentId> --versions <vid> [--enable|--disable] [--trigger instant_hangup|custom] [--status connected|not_connected] [--condition source[.field]:op[:value]]... [--clear-conditions] [--voices @voices.json] [--on-exhausted last|primary|cycle]
cku agents voice-rotation <agentId> --versions <vid> --enable --voices @voices.json
cku agents voice-rotation <agentId> --versions <vid> --trigger custom --status not_connected --condition hangup_reason:equals:no-answer --on-exhausted cycle
```

Memory limits: `maxCalls` `-1`–`200` (`-1` fetches up to 200), `maxDays` `0`–`3650` (`0` means no limit), up to 50 selected agent IDs. Rotation allows up to 20 conditions and 5 voices. Copy each complete voice `configuration` from `cku voices --json`; the CLI checks retry voice provider/model against the live catalogue, but the backend does not. Retry voice is used as-is, not merged over primary. Rotation tracks the same version only; `instant_hangup` matches calls placed after the flag existed.

### Version lifecycle

```bash
cku agents clone-version <id> --versions <src> --name v2 --prompt-type 1 --language hi
cku agents publish <id> --versions <versionId>
cku agents toggle-active <id> --versions <versionId>
```

`--prompt-type` is `0`–`3`; `--language` is one of `en hi kn ta te mr gu bn ml`.
`clone-version --set` only accepts `transcriber`, `secondary_transcriber`,
`voice_configuration`, `secondary_voice_configuration`, `silence_language`.

**Building a pathway (type-3) version from a capabilities (type-2) source:**
```bash
# 1. Clone the source into a new type-3 shell
cku agents clone-version <agentId> --versions <srcVersionId> \
  --name "v_pathway" --prompt-type 3 --language hi

# 2. The clone starts with transitions: [] on every node.
#    Write transitions and other pathway fields via --set --commit (NOT via dashboard PUT —
#    PUT does a shallow merge and silently drops transitions on capabilities):
cku agents update <agentId> --versions <newVersionId> \
  --set '{"capabilities": [...nodes with transitions...]}' \
  --commit "add transitions"

# 3. For systemprompt, snippets and other non-function fields, --set --commit works fine.
#    For functions that fail the built-in validator (nested helper defs with bare returns):
#    use the dashboard PUT route to update them, then do NOT follow with a --commit
#    (a subsequent --set --commit reads the last committed state and reverts any un-committed PUT).
CK_ACCOUNT=<account> cku dashboard api PUT \
  "/v2/agents/<agentId>?version=<versionId>" @functions_payload.json
```

**Transitions persistence trap:** `cku dashboard api PUT /v2/agents/<a>?version=<v>` does a shallow merge on the `capabilities` array — `transitions` fields are silently dropped. Always write transitions through `cku agents update --set @capabilities_array --commit`.

### Commits, compare, revert, v2 save

```bash
cku agents commits <id> [--versions <v>] [--page 2]   # needs only `cku login` (cku 0.10.1+)
cku agents commit <commitId> [--json]                  # --json: the full saved state
cku agents compare <id> --a <vA> --b <vB> [--field model]      # two versions; `diff` is an alias
cku agents compare <id> --a <cA> --b <cB> --commits            # two commits
cku agents revert <id> <commitId> --yes           # rewrites the version to that commit (records a new commit)
# save-v2, delete-version and duplicate below still use the dashboard credential
cku agents save-v2 <id> --versions <v> --set @patch.json --message "why"
cku agents delete-version <id> <versionId> --yes
cku agents duplicate <id> --name "Copy" [--versions v1,v2]
```

`revert` and `delete-version` change a live agent: confirm ids first. `save-v2` sends the `--set` object as is to `PUT /v2/agents`, so unlike `agents update` it does not merge wholesale keys; send the whole object.

### A/B testing

```bash
cku agents ab <id> --versions "<vid1>=60,<vid2>=40"   # ratios sum to 100
cku agents ab <id> --disable
cku agents ab-advanced <id> --show                    # inspect rules first
cku agents ab-advanced <id> --rules @rules.json
```

Advanced A/B is an ordered `if`/`elseif`/`else` chain over call metadata.
`returnType: "version"` pins a version; `"language"` overrides only the
language. Rules run before ratio A/B, and only when the call does not pin a
version. Read with `--show` before writing.

### Phone numbers

```bash
cku agents set-inbound  <id> --number <numberId>
cku agents set-outbound <id> --number <numberId>
cku agents set-outbound <id> --clear
```

One inbound agent per number; the server returns 409 on conflict. An outbound
number may be shared by several agents.

## Calls

```bash
cku calls make --agent <id> --to <number> --test   # --test for a safe trial
cku calls list --limit 20
cku calls get <callId>
cku calls export --start 2026-09-01 --file calls.csv
```

`--var k=v` is repeatable and becomes call metadata. Filters shared by `list`
and `export`: `--type --agent --versions --start --end --batch --hangup
--duration --to --converted --lead --buylead --postcall --provider-type --sid`.

- `--postcall name=true|false` (repeatable) filters on a **boolean** post-call
  variable, e.g. `--postcall dnc_requested=true`. Any other value is rejected:
  the server would ignore it and return every call.
- `--sid <callSid>` finds one call by provider SID with no date window.
- There is no filter for retry count, drop-off reason or excluding test calls on
  this route; the server ignores those. Exclude test calls with `--type`.

### Scheduled calls (dashboard credential)

```bash
cku scheduled queued          # what will actually dial, soonest first
cku scheduled list --page 2   # schedule records, paged (can be tens of thousands)
cku scheduled get <id>        # one record, its completed tries, still queued?
```

Read-only. There is no cancel: the backend's delete re-books a new attempt rather
than cancelling, so cancel from the dashboard.

### Reading a call's raw log

```bash
cku calls logs <callId>
cku calls logs <callId> "grep -iE 'error|warning' /call.log"
cku calls logs <callId> "grep ERROR /call.log | sort | uniq -c | sort -rn | head"
```

A sandboxed in-process shell over `/call.log` — `grep`, `awk`, `sed`, `cut`,
`sort`, `uniq`, `head`, `tail`, `wc`, pipes. **No process is ever spawned**, so
any query is safe. No default query tails the last 100 lines with trace noise
dropped. Logs are kept 7 days; the blob URL is never printed.

This is the fastest way to diagnose a failed call. Start here before theorising.

If a query ends with `The operation was aborted due to timeout` (seen on longer logs, about 190 s and 870 lines, with an older official CLI build; unverified on `cku`), try `wc -l /call.log` and `tail -30 /call.log`, then a narrow `grep -n -E '<few events>' /call.log | tail -20`. Repeating the same query did not help. If those fail too, ask for the log lines pasted from the dashboard and label every conclusion that rests on them as inferred.

## Phone numbers

```bash
cku numbers list
cku numbers catalog          # buyable pool + price
cku numbers buy <numberOrPhone>
cku numbers spam <numberOrPhone> [--off]
cku numbers release <numberOrPhone>
```

Accepts an id *or* the number itself, with or without `+`, spaces or dashes.

## Batches

```bash
cku batches create --file leads.csv --name "Q3 outreach" --agent <id>
cku batches schedule --file leads.csv --name X --at "2026-08-05T10:00:00+05:30" \
  --window 10:00-19:00 --retries 2 --gaps 30,60
cku batches list
cku batches status <batchId>
cku batches send-next-try <batchId>
cku batches download <batchId> --type receipts
```

CSV rows may carry `x_agent_id` and `x_schedule_at` to override per row.

## Simulations

```bash
cku sim models                                           # models allowed for the simulated caller
cku sim create <agentId> --name "cold call" --persona "Busy dealer in Pune" \
  --prompt "..." --criteria "..." \
  --variables '{"lead_id":"900029","city":"Delhi"}' \
  --functions '[{"name":"context_setting","response":{"ok":true}}]'   # "mock":false runs the REAL function
cku sim run <agentId> --tests <id1>,<id2> --versions <v1>,<v2> [--epoch 3] --wait
cku sim runs <agentId>
cku sim results <batchId> --wait --agent <agentId>
cku sim update <testCaseId> --persona "..." --criteria "..."   # only the flags you pass are sent
cku sim delete <testCaseId> --yes
```

- `--persona` sets `userPersona` (who the simulated caller is, tone, what they know), separate from `--prompt` (`userPrompt`, their goal and beats).
- `sim models` lists the models that can play the simulated caller and marks the default.
- `sim update --variables` / `--functions` **replace** the whole map / list.
- `--functions` entries are `{name, mock?, response?}`. `"mock": false` runs the agent's real function (never for WhatsApp functions), so treat it like `agents chat`: it has real side effects.
- `--real-functions` (cku 0.10+) runs **every** function on the version for real, like switching every Mock toggle off in the dashboard; `--functions` entries still win by name. `sim create` reads the functions from `--versions <id>` (default: the agent's default version); `sim update` also needs `--agent <agentId>`.
- `sim results` prints `GRADING FAILED` (and `--wait` exits 1) when the LLM grader crashed (`analysisStatus === 'failed'`), instead of misreporting it as a test failure.

- `--variables` fills the agent's `{{placeholders}}` for that test. Give a JSON
  object (inline or `@vars.json`); numbers and arrays are
  stringified for you, because the backend stores every value as a string.
- `--functions` mocks tool calls: a list of `{name, response}`. An in-call
  function left out of the list is not run for real: it returns a fake
  success. Only an explicit `"mock": false` entry runs the real function.
- **Use `--wait`** instead of polling. It blocks until every result of the batch
  exists (`tests x versions x epoch`), prints a PASS/FAIL table, and **exits 1 if
  any test failed or the wait timed out** (`--timeout <seconds>`, default 600).
  Progress goes to stderr, so `--json` stdout stays parseable. On a timeout the
  run is still going: re-attach with `sim results <batchId> --wait --agent <id>`.
- Without `--wait`, runs are asynchronous: `sim run` returns a batch id and
  `sim results` shows whatever has finished so far.
- `sim delete` needs `--yes` when there is no terminal; without it the command
  fails immediately instead of waiting for a keypress.

### Live test calls (`cku test`, cku 0.10+)

The agent editor's **Test Chat** tab from a terminal: a real test call on the
real call runtime, with the caller typing instead of speaking. Nothing is
mocked, so node switching, function calls and post-call analysis behave as in
production. Use it when you need the real runtime; use `sim` when functions must
be mocked or you need many epochs.

**Every run is a real test call.** All functions run for real (CRM writes,
WhatsApp, webhooks), credits are used, and the call lands in call history. Get
the user's approval before each run, never point it at an agent whose functions
write to production systems without saying so, and pass `--yes` only once
approved.

You play the caller, one turn per command (a background process holds the call
between commands, and ends it after 10 idle minutes):

```bash
cku test start <agentId> [--versions <v>] [--variables @vars.json] --yes --json   # → sessionId, callSid, the agent's opening turn
cku test say <sessionId> "Haan ji, bataiye" --json   # one caller turn → the agent's reply, functions, node switches
cku test end <sessionId> --json                      # hang up → full transcript
```

- Each `say` returns `events`: `agent` (text), `function` (name, arguments),
  `capability` (node switch), `ended` (the agent hung up). When `ended` is true,
  stop and run `end`. The room closes about a second after the agent's goodbye,
  so a hang-up often shows up as an `ended` event on the next `say` instead.
- Write each caller turn the way the persona would speak on a phone: short, in
  their language, with the test move from the scenario. Then grade the
  transcript yourself against the criteria, citing the turn.
- Post-call values arrive after the call: `cku calls list --sid <callSid> --json`.

Or the CLI plays the caller with an LLM and grades the call:

```bash
cku test run <agentId> --test <testCaseId> --yes            # reuse a saved sim test case (persona, prompt, criteria, variables)
cku test run <agentId> --persona "..." --prompt "..." --criteria "..." \
  --llm anthropic [--llm-model <id>] [--judge-model <id>] [--max-turns 20] --yes --json
```

- Providers: `openai`, `anthropic`, `gemini`, `deepseek`, `groq`, `openrouter`,
  `ollama`, or `--llm-url <OpenAI-compatible base URL>` with `--llm-model`.
  Keys come only from the environment (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`,
  ..., or `CKU_LLM_API_KEY`). Without `--llm` it uses the first key it finds.
- Exits 1 when the judge fails the call. `GRADING FAILED` means the judge
  returned no JSON: rerun, do not count it as a failure. `endedBy` says who
  ended the call (`caller`, `agent`, `max-turns`, `timeout`).
- Without `--criteria` the call runs and prints the transcript, ungraded.

### Drafting test cases with AI (dashboard credential)

```bash
cku sim draft-from-call <callId> --version <versionId> [--no-metadata] [--no-functions] [--save]
cku sim generate <agentId> --hint "caller refuses to share OTP" [--version <v>] [--save]
```

Without `--save` the draft is only printed.

### Saved variable sets (dashboard credential)

Named sets of test variables, shared across an agent's tests. These use the
dashboard sign-in below, not `cku login`.

```bash
cku sim variables list <agentId>
cku sim variables show <agentId> <name-or-id>
cku sim variables create <agentId> <name> --variables @vars.json
cku sim variables delete <agentId> <name-or-id> --yes
```

A name that matches more than one set is refused, not guessed; use the id.

## Talking to an agent without a call

```bash
cku agents chat <agentId> --versions <v> --var customer_name=Ravi   --say "Hello?" --say "Who is this?" --say "Not interested"
cku agents chat <agentId> --say "hi" --json > convo.json        # save
cku agents chat <agentId> --history @convo.json --say "again?"  # resume
cku agents chat <agentId> --show-prompt --say "hi"              # rendered prompt
cku agents chat <agentId>                                        # interactive
```

One LLM turn per `--say`, through the version's real prompt and tools, with no
telephony. Stops when the agent calls `end_call`. Use it for a fast check of a
prompt edit before a simulation batch or a test call.

**Custom in-call functions run for real.** Only `end_call`, transfers, hold,
knowledge base, language change, DTMF and the WhatsApp booking link are mocked.
If the version has an in-call function that writes to a CRM or sends a message,
it fires; the command prints `! <name> is not mocked` when that happens. Use a
simulation with `--functions` mocks for those agents.

## Prompt caching

The dashboard's "% cacheable" badge on the system prompt is the share of words before the first `{{var}}` or `{var}`. Provider caches only reuse the prefix before the first changing token, so a low % means almost nothing is cached. "Make cacheable" is a client-side rewrite, not an API: it turns each variable into `<name>` in the body and appends a `# Call variables` block (`- <name> = {{name}}`) at the end. Apply it with a normal `agents update`. Caveats: single-brace text like `{city}` in an example gets converted too, so read the diff; a pre-call function that rewrites the prompt per call still breaks the prefix; run a simulation before moving traffic. Check the effect through `prompt_cache_read_tokens`, `prompt_cache_write_tokens` and `prompt_cache_hit_rate` in `cku kpi rca-timeline` event metadata.

## Analytics

```bash
cku analytics overview
cku analytics performance
cku analytics version <agentId> [--versions <final ids>] [--initial-versions <ids>] [--cohort leads] [--start <date>] [--end <date>]
# --cohort leads = Lead View (each lead counted once, not each call); --initial-versions = calls that started on those versions

# Diagnostics (dashboard credential)
cku analytics failed-responses [--agent a1,a2] [--start 2026-10-01] [--end 2026-10-07] [--response <bucket>] [--limit 25]
cku analytics functions [--agent a1,a2] [--start <date>] [--end <date>]
cku analytics chat [--agent <chatAgentId>] [--start <date>] [--end <date>]
```

`failed-responses --response <bucket>` lists the calls inside one bucket.

### Call analyzers (dashboard credential)

```bash
cku analyzers summary <id> [--batch] [--severity High] [--dimension tone] [--since <d>] [--until <d>]
cku analyzers calls <id> --below-80            # or --severity | --dimension + --category | --var-name + --var-value
cku analyzers call <id> <callId>
```

See `callkaro-ai-auditor`.

## Voices and transcribers

```bash
cku voices --providers                        # which providers, which models
cku voices --provider cartesia --fields       # exact keys that provider takes
cku voices --provider sarvam --language hi
cku transcribers
cku transcribers --provider deepgram --fields
```

`--fields` is the important one: it lists exactly which keys that provider's
`voice_configuration` / `transcriber` object should carry. Writing a key a
provider does not use puts the agent in a state the web UI cannot edit or undo.

### Which models are actually allowed

```bash
cku models                 # per slot, and which field each governs
cku models --slot agent    # the full list for one slot
cku models --json
```

**Models are scoped per slot, and the slots do not agree.** `post-call` is
narrower than `agent`: on one account `gpt-4.1` is an agent model but not a
post-call one. So this is fine:

```bash
cku agents update <id> --set '{"model":"gpt-4.1"}'
```

and this is rejected locally, correctly:

```bash
cku agents update <id> --set '{"postcallmodel":"gpt-4.1"}'
```

`model` and `secondary_model` follow the `agent` slot; `postcallmodel` follows
`post-call`. There are other slots the server exposes (`kpi-rca`, `ai-auditor`,
`simulation`, …) that are not agent fields.

`cku models` reads the account's live list (`/cli/llms`), the same one
`agents update` checks, so a value copied from it is accepted. A model already
saved on the target version is accepted even if the list no longer carries it
(legacy values), and if the list cannot be fetched the CLI warns and lets the
server decide. Transcriber provider and model pairs are checked the same way
against `cku transcribers`.

## Dashboard commands need a second credential

`cku kpi`, `cku analyzers` and `cku sim variables` talk to the **dashboard** API, not
`/cli/*`. They need their own sign-in:

```bash
cku dashboard login      # separate from `cku login`
cku dashboard whoami     # is the stored token still valid?
cku dashboard probe      # which dashboard routes this token can reach (read-only)
cku dashboard logout
```

Without it these commands fail with `Run 'cku dashboard login'`. That is not a
bug and not a fixable-with-retry condition — the two credentials are genuinely
separate and neither works for the other.

| | `cku login` | `cku dashboard login` |
|---|---|---|
| grants | `/cli/*` — agents, calls, numbers, batches | `/pending-tasks`, `/kpi-manager`, `/v1/*` |
| token | `ck_…` | dashboard JWT (a cookie) |
| lifetime | until logout or revocation | **24 hours**, no refresh endpoint |
| renews itself? | yes, if the password was stored | yes, if the password was stored |

The dashboard token expires after 24h and the server has no refresh endpoint.
`cku dashboard login` therefore **stores the password by default** (plain text in
the account file, mode 0600 — the same exposure as the tokens beside it), and the
CLI silently signs in again when the token lapses. Pass `--no-save-password` to
opt out; then a long-lived automation that starts failing on `kpi`, `analyzers`
or `sim variables` is just an expired session, and the fix is to re-run
`cku dashboard login`, not to rewrite the script. `cku dashboard logout` removes
the stored password with the session.

### Escape hatch: `cku dashboard api`

For a dashboard route the CLI has no command for yet:

```bash
cku dashboard api GET /v1/test-simulations --query agentId=<id>
cku dashboard api POST /v1/some-route --body '{"a":1}'     # or --body @file.json
```

It uses the stored session, so **never read the token out of the account file or
hand-roll `curl`/`urllib` requests** — that is exactly what this replaces. The
path must start with `/` (full URLs are refused), redirects are not followed, and
only GET/POST/PUT/PATCH/DELETE are allowed. The response body is printed as JSON;
a non-2xx prints `HTTP <status>` and the full error body to stderr and exits 1.
Prefer a real command when one exists.

## KPI manager and the pending-task board

`cku kpi` is the only way to reach the pending-task board from a terminal. The
official `ck` has no KPI commands at all.

```bash
cku kpi agents                          # scored agents, names, severity counts
cku kpi tasks --limit 50                # the board
cku kpi show "<taskId>"                 # one card in full, incl. recommended fix
cku kpi board-history --agents <id,id>   # `kpi history` is now the official /cli command
```

Ids contain colons — **quote them** or the shell will misread them.

Every filter runs locally against the whole board, because the endpoint takes no
parameters. They combine with AND and the header reports `matching of total`, so
a narrow result cannot be mistaken for the whole board:

```bash
cku kpi tasks --severity "Very High,High" --column action_items
cku kpi tasks --agent "Retail" --since 7d --assigned none
cku kpi tasks --search "deal closure" --with-calls
```

**Severities are six, not four:** `Very High`, `High`, `Medium`, `Low`,
`Very Low`, `Negligible`. `--column` takes the id or the display label.

Read the **COLUMN** column in the output. `GET /pending-tasks` returns *every*
column, `done` and `rejected` included — a retired card is still returned, so a
card that is closed is not the same as a card that is gone. `--column action_items`
is the "still open" query; an unknown column is an error, never an empty result.

### Writing to the board

```bash
cku kpi create --cause "Agent did not greet" --fix "Add a greeting line" \
               --severity "Very High" --column action_items

cku kpi move "<taskId>" in_progress
cku kpi move "<taskId>" rejected        # this is how a card is retired

cku kpi comment "<taskId>" "Fixed in v3, shipping Thursday"
cku kpi set "<taskId>" --description "Longer context for the card"

cku kpi assignees                       # who a card can go to
cku kpi assign "<taskId>" --to "Poornesh"
cku kpi assign "<taskId>" --to ai_fde --agent <agentId> --versions <v1,v2>

cku kpi target --agent <id> --value 25  # KPI Manager target %
cku kpi rca --agent <id> --since 2026-09-01 --until 2026-09-30

cku kpi assign "<taskId>" --unassign
cku kpi import --file rows.json
cku kpi detach "<taskId>" <attachmentUrl>
cku kpi rca-reports --agent <id> --since 7d
cku kpi rca-timeline <agentId>
cku kpi rca-pdf <agentId> 2026-10-01 [--manual] [--file out.pdf]
cku kpi rca-draft <agentId> --prompt "..." [--save]
cku kpi add-api-source <agentId> --name crm --url https://host/api
cku kpi add-python-source <agentId> --name py --code @source.py
cku kpi add-expr-source <agentId> --name booked --expression "..."
cku kpi remove-source <agentId> <name>
cku kpi set-metric <agentId> --name m --source crm --value yes
cku kpi remove-metric <agentId> <name>

# KPI Manager full config & scheduled KPI Report builder:
cku kpi config <agentId> [--set @config.json] [--enable-rca|--disable-rca] [--enable-report|--disable-report]
cku kpi report schema                   # full variable, dimension & element reference
cku kpi report board-get <agentId> [--json]
cku kpi report set <agentId> [--enable|--disable] [--recipients "a@b.com"] [--min-trigger 08:00] [--max-trigger 20:00] [--interval 24] [--set @report.json]
cku kpi report add-var <agentId> --name booked --expression "is_connected && post_call.test_drive_booked == 'YES'" [--consider-for all,unique]
cku kpi report remove-var <agentId> <name>
cku kpi report add-element <agentId> --type tiles|bar|line|pie|funnel|table|text [--title "..."] [--refs "builtin:total_calls,..."] [--x-axis "dim:postcall:car_name"] [--content "..."] [--cells '[[...]]']
cku kpi report remove-element <agentId> <elementId>
cku kpi report board-preview <agentId> [--interval 168] [--json]   # evaluate live numbers & chart series now
cku kpi report board-export <agentId> [--file report.pdf]          # render and download the A4 PDF report
```

**There is no delete.** Do not look for one and do not try to synthesise it. A
card is retired by moving it to `rejected`, which is reversible. If you need a
card gone from the board permanently, that is a dashboard-side action, not a CLI
one.

**Only `description` is editable after create.** `cause`, `--fix` and
`--severity` are fixed at creation — the board has no route to change them. To
correct one, create a replacement and move the original to `rejected`:

```bash
cku kpi create --cause "corrected cause" --fix "corrected fix" --severity Medium
cku kpi move "<oldTaskId>" rejected
```

`cku kpi target` reads the agent's current config and re-sends it, because the
server replaces the metric *and* the RCA prompt together. You do not need to
pass `--rca-prompt` to keep it, and you should not — a hand-written prompt will
be worse than the one already there.

Assigning to `ai_fde` requires **both** `--agent` and `--versions`; it queues
work that changes a real agent, so confirm the version ids first with
`cku agents versions <agentId>`. `--ab-split` and `--apply-to-published`
widen the blast radius further.

`cku kpi rca` starts a real RCA run over a date range. It is a write against
live agent configuration, not a dry run.

## DND, feedback, knowledge, AI drafting (dashboard credential)

```bash
cku dnd list [--page 1] [--limit 20] [--search 91] [--since <d>] [--until <d>]
cku dnd add +919999999999
cku dnd update <id> +919888888888
cku dnd remove <id1,id2> --yes                 # those numbers can be called again
cku dnd import --phones +91..,+91..            # or --file numbers.txt (newline/comma list or JSON array)

cku feedback list [--status processing|in-review|resolved] [--page 1]
cku feedback create --call <callId> --version <v> --engineer <id> --name "Title" --issue "what went wrong"
cku feedback comment <id> "text"
cku feedback submit-review <id> --calls <url1,url2> --version-url <url> --comment "..."
cku feedback reopen <id> --comment "..."
cku feedback resolve <id> --comment "..."

cku kb list                                  # /cli route; `knowledge` is an alias of `kb`
cku kb dashboard-list                        # dashboard-session list
cku kb dashboard-delete <id> --yes

cku ai function --prompt "..." [--name n] [--description d] [--type t] [--code @old.py] [--vars a,b] [--chat]
cku ai postcall --set @body.json
cku ai audit-strategy <agentId> --prompt "..." [--existing "..."]
cku ai callflow-summary <agentId> --prompt "..." [--existing "..."]
cku ai workflow-code --prompt "..." [--name "Step"] [--key step_1] [--existing @old.py]
```

`ai` commands print a draft only; they never save to an agent.

## Chat agents, audits, secrets

```bash
cku chat-agents list
cku chat-agents update <id> --set '{"name":"X"}'
cku audit-strategies list <agentId>
cku audit-strategies models
cku audit-strategies create <agentId> --strategy "Check for consent before ..."
cku chat-audit models <agentId>                # WhatsApp agents: AI Auditor for chat
cku chat-audit create <agentId> --strategy "..." --pct-per-day 20 --model <name>
cku chat-audit update <agentId> <strategyId> --active|--disable
cku chat-audit batch <agentId> <strategyId> --max 50   # audits now, uses credits
cku chat-audit create <agentId> --strategy "..." --chatflow-summary "stages, required actions, outcome"   # auditor judges against this summary
# Audit results, read-only (cku 0.10.1+, `cku login` only):
cku audit batches [--agent <id>] [--from 2026-11-01 --to 2026-11-14]   # voice audit runs
cku audit summary <batchId>                    # score, severity, categories; --by-strategy takes a strategy id
cku audit calls <batchId> --severity high      # or --below-80 | --category <dimension:category> | --var name=value
cku audit call <batchId> <callId> --json       # one audited call with every issue
cku audit report <batchId> | cku audit strategy-reports
cku chat-audit batches [--agent <id>]          # `reports` is an alias; also strategy-reports
cku chat-audit report <batchId> | cku chat-audit audits <batchId> | cku chat-audit audit <auditId>
cku chat-sim create <chatAgentId> --name "..." --persona "..." --prompt "..." --criteria "..." \
  --mocks '[{"name":"lookup","response":{"ok":true}},{"name":"check_slot","enabled":false}]'   # "enabled":false runs the REAL function
cku chat-sim run <chatAgentId> --tests <ids> --versions <ids> [--epochs 2]
cku chat-sim results <runId>
cku secrets list
cku secrets set MY_KEY          # hidden prompt; --stdin to pipe
```

## Workflows (`cku workflows`)

```bash
cku workflows schema                              # print full node/edge/condition reference
cku workflows list [--search <text>] [--json]
cku workflows get <id> [--json] [--file wf.json]
cku workflows create "Lead follow-up" --file graph.json
cku workflows import --file exported-wf.json [--name "Copy"]
cku workflows update <id> [--name "New"] [--file graph.json]
cku workflows validate [<id>] [--file graph.json] # server-side validation without saving
cku workflows export <id> [--file wf.json]
cku workflows duplicate <id> [--name "Copy"]
cku workflows delete <id> --yes

# Surgical client-side graph edits (fetch -> mutate -> PUT):
cku workflows add-node <id> --type wait --after start-1 --set '{"minutes":30}'
# also: --type inbound (second entry, one per workflow), cancel, resume (branch ends; resume needs an inbound)
cku workflows set-node <id> <nodeId> --name "Day 1 call" --set '{"retries":2}'
cku workflows remove-node <id> <nodeId> [--reconnect] --yes
cku workflows connect <id> --from cond-1 --to end-1 --handle o_1
cku workflows disconnect <id> --from cond-1 --handle o_1

# Enrolled leads, step-by-step run timeline, and call journey:
cku workflows leads <id> [--search <phone>] [--page 1]
cku workflows lead <id> <phone>
cku workflows run <id> <phone> [--json]
cku workflows journey <id> <phone>
```

## Contacts / CRM (`cku contacts`)

```bash
cku contacts list [--search <text>] [--attr city=Pune] [--columns city,stage] [--assigned-to-me]
cku contacts get <phone> [--json]
cku contacts messages <phone> [--channel whatsapp] [--agent-phone-number <n>] [--page 2]   # chat history, newest first
cku contacts create <phone> --attr first_name=Rahul --attr city=Pune --channel whatsapp
cku contacts update <phone> --attr stage=hot --clear callback_time
cku contacts delete <phone> --yes
cku contacts upload leads.csv [--ignore-unknown]
cku contacts export [--attr stage=hot] [--fields phone_number,city] [--file out.csv]

# Enroll contacts into a workflow or call them with a voice agent (always --dry-run first):
cku contacts assign --workflow <id> --attr city=Pune --dry-run
cku contacts assign --workflow <id> --phones +919876543210 --at "2026-12-31T09:30:00" [--force]
cku contacts assign --agent <id> --attr stage=hot --window 10:00-19:00 --retries 2 --gaps 30,60

# CRM attribute schema:
cku contacts attributes list
cku contacts attributes set lead_stage --type enum --label "Lead Stage" --options new,warm,hot
cku contacts attributes delete lead_stage --yes
```

## Newer commands (admin console and dashboard credential)

**Admin console** (`cku admin login` first; the `/monitor/*` cookie, not the `ck_` token):
- `cku admin alerts list|get <id>|summary|history [--page n]|clients` reads Intadmin > Alerts (cku 0.13.0). A rule watches one metric per bot over a rolling window and mails the client's FDEs on a breach; the checker runs every 5 minutes.
- `cku admin alerts create|update <id> --name --metric <m> --threshold <n> [--latency <sec>] [--window 15|30|60|360|1440] [--min-calls n] (--clients <ids> | --all-clients) (--bots <ids> | --all-bots) [--hours HH:mm-HH:mm|all-day] [--emails a,b] [--no-client-fdes] [--exclude <ids>] [--remind 0|1|2|4|8|24] [--test-calls] [--set @rule.json] --yes`. Metrics: `slow_calls` (calls whose avg latency is above `--latency`), `avg_latency`, `functions_failed`, `function_failure_rate`, `apis_failed`, `api_failure_rate`, `connect_rate`/`conversion_rate` (fire **below**), `total_calls`, `audited_calls`, `unique_receipts` (fire below, need `--hours`), `credits_used`, `callflow_accuracy`/`function_accuracy`/`postcall_accuracy` (AI Auditor, below, never count test calls), `calls_per_receipt`, `ssl_expiry` (account-wide, no clients or bots). `update` reads the saved rule and changes only the flags you pass.
- `cku admin alerts enable|disable <id>`, `mute <id> --hours n` (or `--off`), `delete <id> --yes`. Prefer disable or mute over delete: a deleted rule cannot be restored. Creating a rule mails real people; confirm the recipients with the user first.
- `cku admin context list [--search <text>]`, `search "<query>" [--top-k 3] [--min-score 0.5]`, `add|update <versionId> --description <t> [--use-case <t>] [--tags a,b] [--set @f.json]`, `remove <versionId> --yes`. The FDE reference library on `fde-api.callkaro.ai`. Search before building a new agent, never for translation.
- `cku admin bot-failures <agentId> [--api] [--response <text>] [--endpoint <url>] [--version <id>] [--start YYYY-MM-DD --end YYYY-MM-DD] [--limit n]`. Without `--response`: failed LLM/TTS response buckets (with `--api`: failed external API calls). With `--response`: the call ids that hit it.
- `cku admin client-agents <clientId>`, `cku admin client-versions <agentId>`.

**Dashboard credential** (`cku dashboard login`):
- `cku voice-preview --text "<t>" (--agent <id> [--versions <v>] | --set <voice_configuration json>) [--file out.mp3]` writes TTS audio to a file.
- `cku folders list|create <name>|rename <folderId> <name>|delete <folderId> --yes|move <folderId> --agents a1,a2`.
- `cku agents set-languages <agentId> --languages en,hi --versions v1,v2` sets switchable languages on several versions in one call. `cku agents postcall-info <agentId>` lists post-call variables and drop-off reasons.
- `cku analyzers batches`, `batch-create --set @body.json`, `batch-calls <batchId> [--page n] [--export]`.
- `cku chat-agents compare <agentId> --a <vA> --b <vB> [--commits] [--field <name>]` (`cku login` only; `diff` is an alias).
- `cku chat-agents delete-version <agentId> --versions <id>` (refused if published or assigned by another version); `cku chat-agents import --file <path>` creates an agent from export JSON (several `--file` versions become one agent, agent-level fields must match); `cku chat-agents import-versions <agentId> --file <path>` adds versions; `cku chat-agents commits <agentId> [--versions id]`, `cku chat-agents commit <commitId>`, `cku chat-agents revert <agentId> <commitId>` (sets a version back to a commit's saved state).

**Platform groups** (dashboard credential; every command takes `--json`, destructive ones take `--yes`):
- `cku inbox list|unread|handoffs [--channel c]|release <fromId> --channel c [--to-id id]|contact <phone> [--page n --limit n]|clear <phone> --yes|deassign <phone>`; `--number <agentPhone>` scopes to one sender. `release` is a DELETE with a body, so it needs `--channel`.
- `cku wa-campaigns export <id> [--fields a,b --include-chat --file out.csv]|send --set @body.json`. Read-only campaign stats need only `cku login`: `cku whatsapp campaigns [--status completed]`, `cku whatsapp campaign <id>`, `cku whatsapp campaign-daily <id> [--days 14]`, `cku whatsapp template-clicks [templateName]`.
- `cku finetune list|buckets|create-bucket <name>|jobs|status <jobId>|start --set @body.json|add-model <jobId>|cancel <jobId>|delete-record <callId> --yes`.
- `cku team members|roles|create-role <name> --permissions a,b|add-member --name --email [--password --permissions]|update-member <id> ...|remove-member <id> --yes|set-webhook [--url u --headers K:V,K2:V2 --events e1,e2] [--analysis-url u]`. The server field for the analysis webhook is spelled `callAalysisWebhook`; the CLI handles it.
- `cku compliance list|create --gst --username --company [--gst-url --cin-url]|delete <id> --yes`; `cku verified-numbers list|add <phone>|verify <phone> --otp <code>|delete <id> --yes`. `add` sends the OTP, `verify` finishes it.
- `cku integrations list|create --type t [--set @creds.json --tag t]|update <id>|delete <id> --yes|sip|aisensy [--agent id]|hubspot <agentId>|shopify --set @cfg.json`. `aisensy` without `--agent` lists campaigns.

## JSON input: inline vs file

Two parsers, chosen by where the text came from:

- **Inline / argv** — lenient. PowerShell strips double quotes from
  single-quoted arguments, so `--set '{"name":"x"}'` arrives as `{name:x}`.
  The CLI puts the quotes back.
- **File or stdin** — strict. The shell never touched these, so a real typo is
  reported rather than guessed at.

**When a shell is involved, prefer the file form.** It is quote-proof on every
platform:

```bash
cku agents update <id> --set @patch.json
cku agents create --file agent.json
cku agents create < agent.json
```

BOMs are stripped automatically, so a file saved by Windows PowerShell is fine.

## Database-managed fields are rejected

`_id`, `__v`, `createdAt`, `updatedAt`, `userId`, `agentId` in any payload →
hard error. This is deliberate. `cku agents get --json` output includes them, so
do not feed it straight back into `create`. Use `cku agents export`, which is
already sanitised.

## Known gap: export output often fails import

```bash
cku agents export <id> --versions <v> --file a.json
cku agents import a.json --dry-run
```

`export` writes a bare agent object (an array for several versions), and
`import` reads that shape. But the backend's export response leaves out fields
that `import` requires. In a sweep of 109 versions, 95 were rejected, usually
for a mix of `language_switching_instructions`, `silence_instructions`,
`language_lockin_time`, `allowed_languages` and `language_switch_min_words`.
This is a backend gap, not a CLI one.

To round-trip, run `--dry-run`, add each field it names to the JSON, then
re-run. `null` is what the backend stores for an unset field (`[]` for
`allowed_languages`, `3` for `language_switch_min_words`), and
`cku agents get <id> --versions <v> --json` shows that version's real value:

```bash
cku agents get <id> --versions <v> --json > full.json   # has every field
```

Always `--dry-run` first: it validates without creating anything.

## Skill pack

```bash
cku skills install --claude        # this fork's pack
cku skills install --claude --official   # upstream pack
cku skills update                  # refresh every install
cku skills dir --claude            # where it landed
```

Targets: `--claude --cursor --copilot --gemini --windsurf --roo --opencode
--cline --codex --all`, plus `--project` to install into the repo instead of
your user account. Skills ship from GitHub, so a new skill reaches users
without a CLI release.

**Update notices (0.9.4).** After a command finishes, `cku` may print one of
two notices on **stderr**: a newer CLI is on npm (run `cku update`, which also
refreshes skills), or the skill pack repo has changed since it was installed
(run `cku skills update`). If you are an agent and see either, tell the user
and ask before running the update. The check runs in the background at most
once a day and never delays a command. The skill notice needs one
`cku skills install` or `cku skills update` on this version to record what is
installed. `CK_NO_UPDATE_CHECK=1` turns both off; set it in scripts that read
stderr.

## Exit codes and errors

`0` success, `1` handled failure. Errors are written to be **acted on** — they
name the field, state what is allowed, and give the command to run next. Read
the message before retrying; retrying the same command will fail the same way.

Common ones:

| Message | Cause |
|---|---|
| `Invalid id: not a valid id` | invented or malformed id — run the `list` command |
| `Not logged in. Run \`cku login\`` | no session for the account in effect |
| `the stored token was rejected and could not be renewed` | the `ck_` token died and the account kept no password — run `cku login --password` to store one, or `cku login` to sign in again |
| `Run \`cku dashboard login\`` | dashboard command (`kpi`, `analyzers`, `sim variables`) with no dashboard session — a *separate* sign-in from `cku login`, and it expires after 24h |
| `cku admin login` page "refused" / does not load | cku 0.12.0 listened on IPv4 only while the browser resolved `localhost` to IPv6. Fixed in 0.13.0 (`cku update`) |
| `Run \`cku admin login\`` | `cku admin` command with no admin console session, or one that could not renew (old password session, revoked Google grant). A *third* sign-in, Google-only; the user runs it in a terminal with a browser |
| `--versions is required to update version field(s)` | version-level field without a target |
| `Invalid value for "postcallmodel"` | that model is valid for `model` but not for post-call — the slots differ, see `cku models` |
| `contains database-managed field(s)` | round-tripping `get --json` output |
| `Unknown column "…"` | a `--column` value that is not one of the six board columns |
| `Forbidden: no permission` | the account lacks that capability — not a CLI bug |

## Reference

**Every command and flag:** [`REFERENCE.md`](./REFERENCE.md) is an index of all command groups; each links to `reference/<group>.md` with every subcommand's usage, description and flags (generated from the CLI's own command tree, all 405 commands as of cku 0.13.0). Open only the group you need. `cku <command> --help` shows the same on a live install.

Where each group is covered (credential: `ck_` = `cku login`, dashboard = `cku dashboard login`, admin = `cku admin login`, local = no network):

| Group | Credential | Rules and method |
|---|---|---|
| `register`, `login`, `logout`, `whoami` | - | "Which account am I acting as?", "When the token stops working" |
| `accounts` | local | "Which account am I acting as?" (bind a folder with `accounts bind`) |
| `monitor` | ck_ | "Acting on a client account (monitoring mode)" |
| `config`, `update`, `skills` | local | "Before anything else", "Skill pack" |
| `dashboard` | dashboard | "Dashboard commands need a second credential", `dashboard api` escape hatch |
| `admin` (incl. `admin alerts`, `admin context`) | admin | "Working on an account you are not a user in", "Newer commands" |
| `agents` | ck_ (+ dashboard for `save-v2`, `delete-version`) | "Agents" and its subsections; design: `callkaro-voice-agents` |
| `defaults` | ck_ | read before `agents create` ("Since cku 0.12.0") |
| `models`, `transcribers`, `voices`, `voice-preview` | ck_ / dashboard (`voice-preview`) | "Voices and transcribers" |
| `calls`, `scheduled` | ck_ / dashboard (`scheduled`) | "Calls"; API: `callkaro-calls-api` |
| `ongoing` | ck_ | "Calls": `ongoing pause|resume|clear` stop a live queue (account or agent); confirm first |
| `batches` | ck_ | "Batches" |
| `numbers`, `verified-numbers`, `dnd`, `compliance` | ck_ / dashboard | "Phone numbers", "DND, feedback, knowledge" |
| `outbound-strategies` | ck_ | "Since cku 0.12.0"; rules: `callkaro-voice-agents/REFERENCE-settings-playbook.md` |
| `sim`, `test` | ck_ | "Simulations", "Live test calls"; method: `callkaro-qa-framework` |
| `analytics`, `analyzers` | ck_ / dashboard | "Analytics"; reports: `callkaro-funnel-report` |
| `audit-strategies` (alias `audit`) | ck_ | `callkaro-ai-auditor` |
| `kpi` (alias `kpi-manager`) | ck_ / dashboard (board) | "KPI manager and the pending-task board"; method: `callkaro-kpi-manager` |
| `feedback`, `ai`, `finetune` | dashboard | "DND, feedback, knowledge, AI drafting" |
| `kb` (alias `knowledge`) | ck_ / dashboard (`dashboard-*`) | "Since cku 0.11.0", "cku 0.11.1 behaviour" |
| `chat-agents`, `chat-sim` | ck_ | "Chat agents, audits, secrets"; design: `callkaro-chat-agents` |
| `chat-audit-strategies` (alias `chat-audit`) | ck_ | "Chat agents, audits, secrets"; `callkaro-ai-auditor` |
| `secrets` | ck_ | "Chat agents, audits, secrets" (values never in chat) |
| `workflows` | ck_ | "Workflows"; graphs: `callkaro-workflows` |
| `contacts` | ck_ | "Contacts / CRM" |
| `whatsapp`, `wa-campaigns`, `inbox` | ck_ / dashboard | `callkaro-whatsapp` |
| `widgets` (alias `widget`) | ck_ | `callkaro-widget-integrations` (`widgets create|update|logo|install`) |
| `team` | ck_ / dashboard (`dashboard-roles`, `members`, ...) | "Since cku 0.11.0" |
| `folders`, `integrations` | dashboard | "Newer commands"; integrations: `callkaro-widget-integrations` |

## Handbook step to command map

For agent engineering work (`callkaro-agent-design`, `callkaro-agent-review-debug`, `callkaro-qa-framework`), the steps map to these commands. Handbook steps with no CLI command are marked.

| Step | Command |
|---|---|
| Understand a version | `cku agents get <id>`, `cku agents export <id> --versions <v> --file a.json`, `cku agents versions <id>` |
| Valid models, voices, transcribers | `cku models --slot agent`, `cku voices --provider <p> --fields`, `cku transcribers --provider <p> --fields` |
| Write a new version | `cku agents create`, `cku agents clone-version`, then `cku agents update <id> --set @patch.json --versions <new>` |
| Publish | `cku agents publish <id> --versions <v>` (only when asked) |
| Read a call and its log | `cku calls get <id>`, `cku calls logs <id> "grep ..."` |
| Calls across a window | `cku calls list`, `cku calls export --start ...` |
| Create or run simulation cases | `cku sim create`, `cku sim run --wait`, `cku sim results` |
| Analytics | `cku analytics overview`, `performance`, `version <agentId>` |
| Search reference versions for a new build | `cku admin context search "<query>"` (needs `cku admin login`; same index as MCP `search_reference_versions`) |
