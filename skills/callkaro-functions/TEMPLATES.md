# Function skeletons

Skeletons only. Fill them from the design, delete what the agent does not need. Rules behind them are in `SKILL.md`.

## P0 pre-call (update_call_data: true)

```python
async def update_call_data_metadata(call_data: dict) -> dict:
    metadata = call_data.get("metadata", {})
    lead_id = metadata.get("lead_id")
    if not lead_id:
        return call_data
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                "https://api.example.com/lead",
                params={"lead_id": lead_id},
                headers={"client-secret": x_secrets["CLIENT_SECRET"]},
            )
        response.raise_for_status()
        data = response.json().get("data", {})
        for key, value in data.items():
            if key in metadata:          # only refresh known keys
                metadata[key] = value
        call_data["metadata"] = metadata
    except Exception as e:
        # logger.warning, never logger.error (platform docs, pre-call functions)
        logger.warning("P0 fetch failed for lead_id=%s: %s", lead_id, str(e))
    return call_data
```

## Prompt-rewriting pre-call

```python
async def fill_example_block(metadata: dict, system_prompt: str) -> str:
    final_prompt = system_prompt or ""
    value = metadata.get("some_field")
    if value in (None, "", "None"):
        block = "<safe default line>"
    elif <condition decided from metadata>:
        block = "<line or script block for case A>"
    else:
        block = "<line or script block for case B>"
    for token in ("{example_block}", "{{example_block}}"):
        final_prompt = final_prompt.replace(token, block)
    return final_prompt
```

On the merged run `system_prompt` can be a `CapabilitySystemPrompt`, not a `str`: guard with `isinstance(system_prompt, str)` before string methods (runtime reference).

## Timed wrap-up on connection

Example: set native `time_limit` to 300 seconds and queue a private cue 270 seconds after connection. Check actual timing on the target transport. Configure one global `on_connected` function named `timed_wrap_up`, without execution filler. Source-backed draft; live save validation and provider behavior are not verified.

```python
async def timed_wrap_up(ctx: JobContext, metadata: dict):
    """Queue one private wrap-up cue before the native call limit."""
    try:
        session = ctx.primary_session
    except RuntimeError:
        logger.warning("Timed wrap-up skipped: no active session")
        return

    key = "timed_wrap_up_task"
    if key in session.userdata:
        return

    async def cue():
        try:
            await asyncio.sleep(270)
            agent = session.current_agent
            chat = agent.chat_ctx.copy()
            chat.add_message(
                role="system",
                content=("Time to wrap up. Finish the current exchange, then use "
                         "the normal closing. Do not start a new topic or mention this cue."),
            )
            await agent.update_chat_ctx(chat)
        except Exception as exc:
            logger.warning("Timed wrap-up cue failed: %s", type(exc).__name__)

    async def cancel_cue():
        task = session.userdata.pop(key, None)
        if task is not None:
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass

    ctx.add_shutdown_callback(cancel_cue)
    session.userdata[key] = asyncio.create_task(cue())
```

Validate on a disposable version. Verify exactly one cue, no cue after early disconnect, preservation of base instructions, correct active agent, and next-turn visibility after node or language switches. Verify silence does not start speech and the native cutoff still closes the call if cue delivery fails. If a provider drops separate system messages, confirm a supported internal role before switching. Do not use an assistant message as the cue.

## In-call function

```python
async def check_something(ctx: RunContext, customer_value: str) -> dict:
    """Call only after <precondition>. Returns status plus what to say next."""
    if not customer_value.strip():
        return {"status": "error", "message": "customer_value is required"}
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                "https://api.example.com/check",
                json={"value": customer_value},
                headers={"Authorization": "Bearer " + x_secrets["API_KEY"]},
            )
        response.raise_for_status()
        return {"status": "success", "result_words": response.json().get("result_words")}
    except httpx.RequestError:
        return {"status": "error", "message": "service unavailable"}
```

## Post-call override

```javascript
async function fixFieldFromMetadata(context) {
  context.functions_called ||= [];
  context.post_call ||= {};
  context.post_call_detail ||= {};
  const log = { name: "fixFieldFromMetadata", parameters: {}, success: false, response: null, timestamp: new Date().toISOString() };
  try {
    const extracted = context.post_call.some_field;
    if (extracted === 0 || extracted === "0" || extracted === undefined) {
      const fallback = context.call_metadata?.some_field ?? null;
      context.post_call.some_field = fallback;
      context.post_call_detail.some_field = { value: fallback, comment: "replaced from metadata" };
    }
    log.success = true;
    log.response = { some_field: context.post_call.some_field };
  } catch (error) {
    log.response = error?.message || String(error);
  } finally {
    context.functions_called.push(log);
  }
}
```

## Internal metadata cleanup

```javascript
async function cleanupInternalMetadata(context) {
  context.functions_called ||= [];
  const log = { name: "cleanupInternalMetadata", parameters: {}, success: false, response: null, timestamp: new Date().toISOString() };
  try {
    const metadata = context.call_metadata || {};
    const keys = Object.keys(metadata).filter(k => k.startsWith("_"));
    keys.forEach(k => delete metadata[k]);
    log.success = true;
    log.response = { deleted: keys.length };
  } catch (error) {
    log.response = error?.message || String(error);
  } finally {
    context.functions_called.push(log);
  }
}
```

Because post-call functions can run concurrently, any function that needs an internal value reads it from `context.functions_called` instead of metadata.
