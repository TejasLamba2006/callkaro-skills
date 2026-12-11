# `cku skills`

AI skill pack for Claude Code & other agents

### `cku skills install`

download the skill pack for one or more AI coding agents

```
cku skills install [options]

--copilot                          target GitHub Copilot
--gemini                           target Gemini CLI
--cursor                           target Cursor
--windsurf                         target Windsurf
--roo                              target Roo Code
--opencode                         target OpenCode
--cline                            target Cline
--claude                           target Claude Code
--codex                            target OpenAI Codex
--all                              target every supported provider
--project                          install into this project instead of your user account
--official                         install the upstream pack instead of this fork's
```

### `cku skills update`

re-download the latest skill pack (refreshes every install if no flag given)

```
cku skills update [options]

--copilot                          target GitHub Copilot
--gemini                           target Gemini CLI
--cursor                           target Cursor
--windsurf                         target Windsurf
--roo                              target Roo Code
--opencode                         target OpenCode
--cline                            target Cline
--claude                           target Claude Code
--codex                            target OpenAI Codex
--all                              target every supported provider
--project                          update this project's copy only
--official                         update from the upstream pack instead of this fork's
```

### `cku skills dir`

print the selected install location(s)

```
cku skills dir [options]

--copilot                          target GitHub Copilot
--gemini                           target Gemini CLI
--cursor                           target Cursor
--windsurf                         target Windsurf
--roo                              target Roo Code
--opencode                         target OpenCode
--cline                            target Cline
--claude                           target Claude Code
--codex                            target OpenAI Codex
--all                              target every supported provider
--project                          print project location(s)
```
