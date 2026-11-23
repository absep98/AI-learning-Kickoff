# Day 46 - My First MCP Server

**Status: built and verified.** `projects/day-46-mcp/notes_server.py` exposes `read_day_note` and `get_time` as MCP tools. The MCP Inspector listed and ran both, and Claude Code reports the server as connected.

## The idea

- **Tool calling (Days 43-45):** the tool is a function inside my own script, and only that script can use it.
- **MCP (Model Context Protocol):** the tool lives in a separate small server; any MCP client (Inspector, Claude Code, Claude Desktop, an IDE) can ask it what tools it has and call them. Like USB-C: one standard plug between AI apps and tools.
- Three roles: **server** (has the tools), **client** (connects, lists, calls), **model** (decides which tool).
- Why a separate server: reuse across apps, one place to fix a tool, separation from any one app's code.
- A server can offer tools, resources and prompts; mine offers tools only.

## What was built

- `MCPServer("notes")`, a function per tool decorated with `@mcp.tool()`, and `mcp.run()`. The docstring becomes the tool description and the type hints become the parameter schema, so no hand-written JSON schema.
- Tested with the MCP Inspector (`npx @modelcontextprotocol/inspector python notes_server.py`). Its message log shows the protocol: `initialize` (handshake), `notifications/initialized`, `tools/list` (discovery), plus empty `resources/list` and `prompts/list`.
- Registered with Claude Code: `claude mcp add notes -- python <full path>/notes_server.py`; `claude mcp list` shows `notes: ... ✔ Connected`.

## What I learned

- `mcp` 2.x renamed `FastMCP` to `MCPServer` (`from mcp.server.mcpserver import MCPServer`). The error message said so; the library version matters, and old examples (and an assistant's memory) go stale.
- A server loads fine and fails only when a tool runs: `days_dir` was undefined (the variable on line 6 had a different name), so the Inspector showed "Tool Error" only on the first call. Test each tool, not just startup.
- Edits to a server file need a server restart.
- Do not paste the Inspector URL with its token.

## Real mistakes made

1. Left `...` as a function body (copied from an example); left a docstring-only function that would return `None`.
2. Used the file name (`try_tools.py`) as a variable name, then a different name than the one the function used (`days_dir`).
3. Could not say what is different about where the tool lives, or why a separate server is useful (reuse, one place to fix, separation).

## Client test result (2026-11-23)

- A first chat answered "what did I learn on day 42?" by reading the file with Claude Code's own `Glob`/`Read` tools. The built-in tools competed with my MCP tool, so that was not a test of the server.
- Asking by name ("use the `read_day_note` tool from the `notes` MCP server") in a new chat did not find it at first: a project `.mcp.json` is read only from the folder the session was opened in. The server was defined in `projects/day-46-mcp/.mcp.json`, but the chat was opened at the repo root.
- Fix: run `claude mcp add --scope project notes -- python <full path>/notes_server.py` **from the repo root** (writes a root `.mcp.json`), reload the window, start a new chat. Then the chat showed a tool call `Notes [read_day_note]` whose output was the real Day 42 note. MCP works end to end.
- The `.mcp.json` files contain an absolute local path, so they are not committed.

## Where we left off

- (Done, see above.) A client can discover and call the server.
- Revision block owed (six sessions); open topics: tool-call safety (what validation stops and what it doesn't), `quote_in_context` proves existence not support, embedding threshold scale, `arguments` is a JSON string.
- Next ideas: give the MCP server a second tool that takes a search term; call my server from my own Python client; then replace `model_plan_action` in the live assistant with tool calling.
