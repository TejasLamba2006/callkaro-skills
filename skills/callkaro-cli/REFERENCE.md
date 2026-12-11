# cku: command reference

Generated from the CLI's own command tree. Do not hand-edit: in the CLI repo run `npm run build && node scripts/gen-cli-reference.js`.

Start at [SKILL.md](./SKILL.md): it has the decision rules and the traps. These files are the exhaustive
list of every command and flag, one file per group. Open only the group you need.

Global: `-v, --version` show version; `-h, --help` on any command shows its flags.

| Group | Commands | What it is | File |
|---|---:|---|---|
| `register` | 1 | create an account (Google, or email + password + OTP) | [reference/register.md](./reference/register.md) |
| `login` | 1 | sign in through your browser (no password in the terminal) | [reference/login.md](./reference/login.md) |
| `logout` | 1 | revoke this session and clear the stored token | [reference/logout.md](./reference/logout.md) |
| `whoami` | 1 | show the logged-in account details | [reference/whoami.md](./reference/whoami.md) |
| `dashboard` | 5 | sign in to the CallKaro web dashboard (a different credential from the ck_ token) | [reference/dashboard.md](./reference/dashboard.md) |
| `admin` | 41 | the internal admin console: client accounts, analytics, and the console writes | [reference/admin.md](./reference/admin.md) |
| `models` | 1 | list the models the server accepts, per slot | [reference/models.md](./reference/models.md) |
| `kpi` | 52 | KPI manager. Official (/cli, ck_ token): list, get, update, delete, history, rca-preview, rca-run, report ... Board (dashboard session, `cku dashboard login`): agents, tasks, create, move, board-history, report board-get ...  | [reference/kpi.md](./reference/kpi.md) |
| `widgets` | 7 | Embed widgets: put a chat or voice agent on a website or app | [reference/widgets.md](./reference/widgets.md) |
| `outbound-strategies` | 7 | Outbound phone number strategies: agents dial from an ordered list of your numbers with working hours and daily caps | [reference/outbound-strategies.md](./reference/outbound-strategies.md) |
| `defaults` | 1 | platform default config for new voice agents (list, or read one by type + language) | [reference/defaults.md](./reference/defaults.md) |
| `analyzers` | 10 | call analyzers and audit reports (needs `cku dashboard login`) | [reference/analyzers.md](./reference/analyzers.md) |
| `config` | 1 | show effective CLI settings and session status | [reference/config.md](./reference/config.md) |
| `accounts` | 6 | manage multiple saved logins | [reference/accounts.md](./reference/accounts.md) |
| `monitor` | 4 | act on a client account assigned to you (official 5.0 `accounts`, renamed) | [reference/monitor.md](./reference/monitor.md) |
| `update` | 1 | upgrade the CLI to the latest release, then refresh the skill pack | [reference/update.md](./reference/update.md) |
| `secrets` | 4 | manage encrypted account secrets | [reference/secrets.md](./reference/secrets.md) |
| `kb` | 7 | knowledge bases: index PDF/CSV/TXT files and attach them to voice agent versions | [reference/kb.md](./reference/kb.md) |
| `team` | 14 | team members and roles: who can access the account and what they can do. Official (/cli): permissions, list, add, update, remove, roles. Dashboard session: members, dashboard-roles, create-role, add-member, update-member, remove-member, set-webhook | [reference/team.md](./reference/team.md) |
| `workflows` | 29 | manage workflows (graphs of calls, WhatsApp, waits, conditions) | [reference/workflows.md](./reference/workflows.md) |
| `contacts` | 12 | manage CRM contacts, attributes, imports, exports and assignment | [reference/contacts.md](./reference/contacts.md) |
| `agents` | 30 | manage voice agents | [reference/agents.md](./reference/agents.md) |
| `chat-agents` | 18 | manage chat agents | [reference/chat-agents.md](./reference/chat-agents.md) |
| `skills` | 3 | AI skill pack for Claude Code & other agents | [reference/skills.md](./reference/skills.md) |
| `whatsapp` | 9 | manage WhatsApp numbers (from your linked Meta WhatsApp Business Account) | [reference/whatsapp.md](./reference/whatsapp.md) |
| `numbers` | 6 | manage phone numbers | [reference/numbers.md](./reference/numbers.md) |
| `voices` | 1 | list TTS voices, providers and models | [reference/voices.md](./reference/voices.md) |
| `voice-preview` | 1 | synthesize TTS preview audio to a file (POST /v2/agents/voice-preview) | [reference/voice-preview.md](./reference/voice-preview.md) |
| `folders` | 5 | manage agent folders (dashboard session) | [reference/folders.md](./reference/folders.md) |
| `inbox` | 7 | WhatsApp/voice inbox and human handoff (dashboard session) | [reference/inbox.md](./reference/inbox.md) |
| `wa-campaigns` | 2 | WhatsApp campaign export and bulk send (dashboard session) | [reference/wa-campaigns.md](./reference/wa-campaigns.md) |
| `finetune` | 9 | fine-tuning records, buckets and jobs (dashboard session) | [reference/finetune.md](./reference/finetune.md) |
| `compliance` | 3 | compliance records (dashboard session) | [reference/compliance.md](./reference/compliance.md) |
| `verified-numbers` | 4 | verified phone numbers (dashboard session) | [reference/verified-numbers.md](./reference/verified-numbers.md) |
| `integrations` | 8 | third-party integrations (dashboard session) | [reference/integrations.md](./reference/integrations.md) |
| `transcribers` | 1 | list transcriber providers, models and languages | [reference/transcribers.md](./reference/transcribers.md) |
| `scheduled` | 3 | scheduled calls, read-only (needs `cku dashboard login`) | [reference/scheduled.md](./reference/scheduled.md) |
| `calls` | 5 | calls: place & history | [reference/calls.md](./reference/calls.md) |
| `ongoing` | 4 | ongoing/live call queues | [reference/ongoing.md](./reference/ongoing.md) |
| `analytics` | 6 | analytics & performance | [reference/analytics.md](./reference/analytics.md) |
| `batches` | 8 | batch calls | [reference/batches.md](./reference/batches.md) |
| `sim` | 14 | agent simulations & test cases | [reference/sim.md](./reference/sim.md) |
| `test` | 5 | live test calls against the real call runtime; you or an LLM play the caller (functions RUN FOR REAL) | [reference/test.md](./reference/test.md) |
| `chat-sim` | 7 | chat agent simulations & test cases | [reference/chat-sim.md](./reference/chat-sim.md) |
| `chat-audit-strategies` | 12 | AI Auditor strategies for WhatsApp chat agents | [reference/chat-audit-strategies.md](./reference/chat-audit-strategies.md) |
| `audit-strategies` | 12 | AI Auditor audit strategies | [reference/audit-strategies.md](./reference/audit-strategies.md) |
| `dnd` | 5 | do-not-disturb list (needs `cku dashboard login`) | [reference/dnd.md](./reference/dnd.md) |
| `feedback` | 6 | call feedback tickets (needs `cku dashboard login`) | [reference/feedback.md](./reference/feedback.md) |
| `ai` | 5 | AI drafting helpers (needs `cku dashboard login`) | [reference/ai.md](./reference/ai.md) |

405 commands in 49 groups.
