# Day 45 - The Tool-Calling Loop, Validation In Code, And What Happens Without Tool Results

**Status: working in a scratch script (`projects/day-43-tool-calling/try_tools.py`). Not yet in the live assistant.**

## What was built

- `run_tool(name, args)`: one branch per tool, `read_day_note` checks that `day` is an integer, `get_time` returns date and time, anything else returns `"error: unknown tool"`. Errors are returned as strings, not raised, so the model can see them.
- The loop: `for step in range(5)`: call the model; if `msg.tool_calls` is empty, print `msg.content` and stop; otherwise append the assistant message, then for each `tool_call` parse `json.loads(arguments)`, run `run_tool`, and append a `role: "tool"` message with `tool_call_id`.

## What I learned

- Models differ: `gpt-oss-20b` asked for one tool at a time, `qwen/qwen3.8-27b` asked for both in one turn. The loop must handle either, and every `tool_call_id` needs its own tool message.
- **Missing tool results make the model invent them.** Before I ran the tools, the model "read" a Day 42 note about the Transformer architecture and said it was June 10, 2025. Both were made up (the real note is about the grounding check). It is the Day 42 provenance problem again, with a different cause: a gap in the conversation. The API did not complain.
- A tool that returns less than the question needs (`HH:MM` only) leaves a gap the model fills by guessing (the date). Return the full fact.
- Why validate tool name and arguments in code: the model's output is untrusted. Bad input crashes (`f"{day:02d}"` on a string is a `ValueError`) and, with powerful tools, forged or injected calls could do real damage. Code cannot be talked into things.
- `tool_call_id` identifies one request (not one tool) and keeps results matched to requests. `run_tool` never sees it.
- Different checks guard different things: `run_tool` checks what the model asked for; `tool_call_id` keeps answers matched to questions.

## Real mistakes made

1. `args == "day"` compared a dict to a string, so the branch never ran; a valid call had no `return`.
2. Deleted the old first call but left code that used `response` (NameError); `"%Y-%m-%d%H:%M"` missing a space.
3. Thought `run_tool` would catch a wrong `tool_call_id`.
4. Said `read_day_note` takes a string (it takes an integer); thought bad input gives a weird answer (it crashes).

## Where we left off

- Wrap `json.loads(c.function.arguments)` in `try/except` (the model's JSON can be broken); say something when the loop hits the step cap without an answer.
- Revision still owed: statelessness of call 2, embedding threshold scale, rate-limit count (second correct), `arguments` as a JSON string.
- Then: replace `model_plan_action` in the assistant with tool calling (in `day-27/awesome-project`, copying helpers, not importing), then MCP.

## Added on 2026-11-16 (hardening the loop)

- `try/except json.JSONDecodeError` around `json.loads(arguments)`, with `args = {}` in the `except`. Without it, a failed parse leaves `args` holding the previous call's value (or undefined), so a tool can silently run with the wrong tool's inputs.
- `for ... else`: the `else` lines up with the `for` and runs only if the loop finished without `break`. Used for "gave up after 5 steps". Mis-indented one level deeper it attaches to the inner loop and prints every round.
- `try/except groq.BadRequestError` around the model call with `continue` (uses one of the 5 steps as the retry). `qwen/qwen3.8-27b` sometimes writes a mangled tool name (`read Day_note`) and Groq returns `400 tool_use_failed`; the same input worked on the next run, so even at `temperature=0` the output can vary and a retry helps. (The three identical failures from `gpt-oss-20b` were not random.)
- `except groq.BadRequestError` evaluates the name only when an error occurs, so a missing `import groq` hides until the failure it was meant to handle.
- I said an earlier crash was "failure A"; the same error appeared with correct code, so it was the glitch. Test the guess before stating it.
- Statelessness check: sending tool results without the model's own `tool_calls` message still worked on Groq with Qwen (my prediction of an API error was wrong), but stricter providers may reject it. Send all three parts.
