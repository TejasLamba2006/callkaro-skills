# CallKaro Skills

Small helpers for working with CallKaro AI. Each folder under `skills` covers one part of the platform, built from the public docs at docs.callkaro.ai.

I put these together after clicking through the dashboard and reading the docs end to end. They are meant for Claude Code and similar agents, but humans can read them too.

## What is inside

- `callkaro-features` for the catalogue of every CallKaro feature: what it is, when to use it, the field or `cku` command, and which skill covers it
- `callkaro-voice-agents` for building voice agents, prompts, voices, transcribers, versions, functions, secrets, knowledge bases, plus a settings playbook (advanced silence, gender detection, LLM failover, outbound number strategies, JS A/B routing, Wait nodes, per-KB settings)
- `callkaro-cli` for driving everything from the terminal with `cku`: agents, calls, numbers, batches, simulations, analytics, multi-account switching, and the dashboard-side KPI board (`cku kpi`) with its own separate sign-in
- `callkaro-mcp` for the remote CallKaro MCP server: MCP vs `cku` decision table, the rules that prevent wrong-account and partial-object damage, and a one-command setup script for Claude Code, Codex, Cursor and VS Code
- `callkaro-workflows` for Workflows: step types, Conditions and value sources, the importable JSON file, enrolling from the CRM or `POST /workflow/assign`, reading run timelines
- `callkaro-kpi-manager` for KPI Manager: data sources, metrics and targets, the RCA prompt, daily 5 AM IST pass, RCA reports and root causes, Pending Tasks board, manual RCA, troubleshooting
- `callkaro-ai-auditor` for AI Auditor: audit strategy, filters, sampling, extra variables, Audit Reports (strategy and batch views), scores, issue severity, turning findings into fixes
- `callkaro-funnel-report` for conversion funnel reports: ask-first discovery, cku pull, stage rules, LLM drop-reason audit, multi-sheet Excel workbook, A4 RCA PDF, independent verification
- `callkaro-ultimate-rca` for a full agent RCA from six inputs: lead-level funnel with minutes and cost per lead, every call read by subagents (call flow, functions, capability and language switches), disposition by funnel stage, and an Issues sheet (exact script line, step-by-step fix, 3+ sample calls) ready for Google Sheets and a manual listening pass
- `callkaro-make-callflow` for a self-contained, CallKaro-branded interactive HTML call-flow page of an agent version, with the client logo fetched from their site: auto-laid-out nodes with spoken lines, decisions, loop-backs and global nodes, click-to-trace panel, search, and cards for objections, guardrails, config and post-call fields
- `callkaro-chat-agents` for WhatsApp and Instagram chat agents
- `callkaro-calls-api` for outbound calls, campaigns, schedules, history
- `callkaro-webhooks` for realtime events like call ended and message status
- `callkaro-whatsapp` for number connect, templates, campaigns, inbox
- `callkaro-widget-integrations` for the voice and chat website widgets and CRM links like HubSpot
- `callkaro-qa-ops` for audits, feedback, analytics, pricing, daily ops
- `callkaro-qa-grader` for grading QA test calls by fault layer and disposition
- `callkaro-prompt-style` for the plain-text house style: de-markdown, banners, SSML pauses, custom begin message, placeholder-safe rewrites
- `callkaro-conversational-voice` for making voice agents sound human: short turns, goals over scripts, example exchanges, rationed fillers, prompt size vs latency, Hinglish and multilingual switching, testing
- `callkaro-language-switching` for implicit, silent language switching: the paste-in Section 0A, the config-agreement table (`language_switch_min_words`, `allowed_languages`, transcriber, `end_call_msg`), a 12-utterance test script, failure fixes
- `callkaro-language-packs` for per-language packs (Hindi/Hinglish, Tamil, Telugu, Kannada, Malayalam): re-author-never-translate, preferred spoken words, English words natives keep, honorifics, transcriber mishearings, language parity between sibling versions
- `callkaro-conversational-agents` for writing a semi-scripted agent body: SAY vs composed lines, the paste-in Section 0B, call-flow steps, objections, the fifteen cases, writing each Indian language, review checklist
- `callkaro-agent-design` for designing an agent before any prompt: intake, choosing single prompt vs multi-prompt vs pathway, base vs capability, sizing, precompute in pre-call functions, the design deliverable
- `callkaro-functions` for pre-call, in-call, on_connected and post-call functions: contracts, execution order, global vs scoped, internal metadata, override and failsafe patterns, skeleton code
- `callkaro-post-call` for post-call variables, the analysis prompt, `conversion_reason`, dispositions, the per-duration model strategy, webhook vs post-call function
- `callkaro-agent-review-debug` for the 7-layer review order and the root-cause debug method (evidence, frequency, layer, smallest fix, verify), no patching with another NEVER line
- `callkaro-qa-framework` for standard QA: branch enumeration, simulation test cases, manual cases, scoring (pass at 85 with critical cases 5 of 5), workbook layout

## Install

### Claude Code plugin (recommended)

This repo is a Claude Code plugin marketplace. One plugin, twenty-seven skills.

```
/plugin marketplace add TejasLamba2006/callkaro-skills
/plugin install callkaro-skills@callkaro
```

Restart Claude Code after install. Type `/` plus the skill name to confirm it shows up, e.g. `/callkaro-calls-api`. The plugin manifest lives in `.claude-plugin/` and lists all twenty-seven skills, so updates come through `/plugin update`.

### npx skills CLI (any harness)

Works with Claude Code, Cursor, Codex, Windsurf, and other supported agents. Run in your project dir:

```bash
npx skills add TejasLamba2006/callkaro-skills
```

Variants:

```bash
npx skills add TejasLamba2006/callkaro-skills -g                             # global, all projects
npx skills add TejasLamba2006/callkaro-skills -s callkaro-calls-api -g    # one skill only
npx skills add TejasLamba2006/callkaro-skills --all                       # all skills, all agents, no prompts
```

Day to day:

```bash
npx skills list                                                           # what is installed
npx skills use TejasLamba2006/callkaro-skills@callkaro-calls-api          # try one without installing
npx skills update                                                         # pull latest
```

### With the `cku` CLI

If you already have `cku` (`npm install --global callkaro-cli-unofficial`), it installs and refreshes this pack itself, and from 0.9.4 it tells you when the pack has changed since you installed it:

```bash
cku skills install --claude      # or --cursor, --codex, --all; add --project for this repo only
cku skills update                # refresh every place it is installed
```

### Manual copy (any agent)

If your harness does not support plugins, copy the folders directly:

```bash
# user scope, works in every project
git clone https://github.com/TejasLamba2006/callkaro-skills.git /tmp/callkaro-skills
mkdir -p ~/.claude/skills
cp -r /tmp/callkaro-skills/skills/* ~/.claude/skills/
```

```bash
# project scope, checked into your repo
mkdir -p .claude/skills
cp -r /path/to/callkaro-skills/skills/* .claude/skills/
```

Update later with `git pull` in the clone and copy again.

### Other harnesses

- Codex / Cursor / Windsurf / generic agents: copy the `skills/` folder into your project (e.g. `./skills/` or `./.agent/skills/`) and point the agent at the matching `SKILL.md`. The files are plain markdown with curl and payload examples, no build step needed.
- Plugin style loaders: if your harness supports skill plugins, register each folder under `skills/` as one skill. Entry file is always `SKILL.md`.
- Manual use: open the skill file for your task and follow it. Example: to place a call, open `callkaro-calls-api` and use the outbound curl with your `X-API-KEY`.

## How to use

Pick the skill that matches your task. Each SKILL.md has the endpoints, payloads, and gotchas inline so you do not need to hunt through docs.

## Sources

All content comes from https://docs.callkaro.ai (213 pages, last checked 9 Dec 2026; every page is also served as markdown at `<url>.md`, with an index at `/llms.txt`) plus a live pass over the dashboard. If docs and dashboard disagree, trust the dashboard and file it as a bug.

### Credits for `callkaro-conversational-voice`

The general voice-agent guidance in that skill is summarised from these articles and docs. Thanks to their authors:

- [ElevenLabs: Audio Tags List](https://elevenlabs.io/blog/elevenlabs-audio-tags-list)

- [LiveKit: Prompting voice agents to sound more realistic](https://livekit.com/blog/prompting-voice-agents-to-sound-more-realistic)
- [Vapi: Voice AI Prompting Guide](https://docs.vapi.ai/prompting-guide)
- [Ultravox: Prompting Guide](https://docs.ultravox.ai/gettingstarted/prompting)
- [Deepgram: Prompting Voice Agents](https://developers.deepgram.com/docs/prompting-voice-agents)
- [Deepgram: Backchannels vs Interruptions in Voice Agents](https://deepgram.com/learn/backchannels-vs-interruptions-voice-agents)
- [Deepgram: Hinglish Voice AI, why ASR fails and how to fix it](https://deepgram.com/learn/hinglish-voice-ai-speech-recognition)
- [CloudTalk: VoiceAgent Prompt Best Practices](https://help.cloudtalk.io/en/articles/11058815-voiceagent-prompt-best-practices)
- [Famulor: How to Write an AI Voice Agent System Prompt in 2026](https://www.famulor.io/blog/how-to-write-an-ai-voice-agent-system-prompt-in-2026)
- [Auto Interview AI: Handling Interruptions, Filler Words, and Latency](https://www.autointerviewai.com/blog/prompt-engineering-voice-ai-interruptions-latency-2026)
- [Retell AI: How Real-Time Voice AI Actually Works](https://www.retellai.com/blog/how-real-time-voice-ai-works-stt-llm-tts)
- [Dapta: Best AI Voice Agents in 2026](https://dapta.ai/blog-posts/best-ai-voice-agents/)
- [DEV Community: AI Voice Agent Prompt Engineering & Conversation Design](https://dev.to/moisi_trungu_31647b7ac300/ai-voice-agent-prompt-engineering-conversation-design-5fk3)
- [SquadStack: Can AI Voice Agents Handle Hinglish and Code Switching?](https://www.squadstack.ai/blog/can-ai-voice-agents-handle-hinglish-and-code-switching)
- [Rootle: Regional Language Mistakes Multilingual Voice AI Makes in India](https://rootle.ai/blog/multilingual-voice-ai-mistake/)

The CallKaro-specific findings (transcriber language list, switch threshold, `<Wait>` stripping, the account audit numbers) come from testing live agents on the platform, not from these sources. Several sources are vendor blogs, so read their product claims with that in mind; the general advice is consistent across them.

## Contribute

Found something stale. Open an issue or send a PR with the doc link and what changed. Keep it short.
