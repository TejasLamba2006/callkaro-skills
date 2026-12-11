# `cku kb` (alias: knowledge)

knowledge bases: index PDF/CSV/TXT files and attach them to voice agent versions

### `cku kb list`

list knowledge bases

```
cku kb list [options]

--json                             output raw JSON
```

### `cku kb create`

index a PDF, CSV or TXT file as a knowledge base

```
cku kb create [options]

--name <name>                      knowledge base name
--file <path>                      local .pdf/.csv/.txt (max 50 MB)
--embed-columns <cols>             CSV only: comma-separated headers to embed (default all)
```

### `cku kb delete`

delete a knowledge base and its vectors

```
cku kb delete [options] <id>

--yes                              skip confirmation
```

### `cku kb attach`

attach a KB to a voice agent version, or update its settings (settings are per KB)

```
cku kb attach [options] <agentId>

--replace                          replace the current list
--versions <versionId>             agent version to change
--kb <ids>                         comma-separated knowledge base ids
--when-to-use <text>               required for each attached KB: when the agent should search it (max 300 chars)
--top-k <n>                        chunks per query, 1-20 (default 5)
--similarity <pct>                 minimum similarity percent, 0-100 (default 75)
--query-prompt <text>              how the agent phrases the search query
--commit <msg>                     commit message, 10-500 chars (default: a generated one)
```

### `cku kb detach`

remove knowledge bases (and their settings) from a voice agent version

```
cku kb detach [options] <agentId>

--versions <versionId>             agent version to change
--kb <ids>                         comma-separated knowledge base ids
--when-to-use <text>               required for each attached KB: when the agent should search it (max 300 chars)
--top-k <n>                        chunks per query, 1-20 (default 5)
--similarity <pct>                 minimum similarity percent, 0-100 (default 75)
--query-prompt <text>              how the agent phrases the search query
--commit <msg>                     commit message, 10-500 chars (default: a generated one)
```

### `cku kb dashboard-list`

list knowledge documents via the dashboard session (official `list` is the /cli one)

```
cku kb dashboard-list [options]

--json                             raw JSON
```

### `cku kb dashboard-delete`

delete a document via the dashboard session (official `delete` is the /cli one)

```
cku kb dashboard-delete [options] <id>

--yes                              skip confirmation
--json                             raw JSON
```
