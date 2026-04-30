## Terminal Agent (LangGraph + OpenAI + MCP)

This repo runs a terminal-only chat agent with optional MCP tool connections (e.g. Notion, Gmail).

### Setup

1. Copy `.env.example` → `.env` and fill:
   - `LLM_API_KEY`
   - `LLM_MODEL`
   - (optional) `BASE_URL`, `TEMPERATURE`
2. (optional) Configure MCP servers:
   - Recommended: `MCP_SERVERS` as a JSON array of server configs
   - Convenience env vars: `NOTION_MCP_COMMAND`/`NOTION_MCP_ARGS`, `GMAIL_MCP_COMMAND`/`GMAIL_MCP_ARGS`

### Run

From the repo root:

- `python main.py`

You can exit with `exit`, `quit`, `:q`, `Ctrl+C`, or `Ctrl+D`.
