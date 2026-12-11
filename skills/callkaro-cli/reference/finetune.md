# `cku finetune`

fine-tuning records, buckets and jobs (dashboard session)

### `cku finetune list`

list fine-tune records

```
cku finetune list [options]

--page <n>                         page
--json                             raw JSON
```

### `cku finetune buckets`

list buckets

```
cku finetune buckets [options]

--json                             raw JSON
```

### `cku finetune create-bucket`

create a bucket

```
cku finetune create-bucket [options] <name>

--json                             raw JSON
```

### `cku finetune jobs`

list jobs

```
cku finetune jobs [options]

--page <n>                         page
--limit <n>                        page size (default 100)
--json                             raw JSON
```

### `cku finetune status`

job status

```
cku finetune status [options] <jobId>

--json                             raw JSON
```

### `cku finetune start`

start a fine-tune job

```
cku finetune start [options]

--set <json|@file>                 request body
--json                             raw JSON
```

### `cku finetune add-model`

register a finished job's model

```
cku finetune add-model [options] <jobId>

--json                             raw JSON
```

### `cku finetune cancel`

cancel a job

```
cku finetune cancel [options] <jobId>

--json                             raw JSON
```

### `cku finetune delete-record`

delete a fine-tune record

```
cku finetune delete-record [options] <callId>

--yes                              skip the confirmation
--json                             raw JSON
```
