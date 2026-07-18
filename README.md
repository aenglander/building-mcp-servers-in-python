# Building MCP Servers in Python

Talk deck + runnable example code for building [Model Context Protocol](https://modelcontextprotocol.io)
servers in Python — from a FastMCP decorator to an authenticated, deployed server.

## What's in here

```
Building MCP Servers in Python/
├── slides.html          ← the full 35-slide deck (self-contained, open in any browser)
├── README.md            ← this file
└── code/
    ├── shared_tools.py         Tool logic, framework-agnostic (add_numbers, get_time)
    ├── mcp_server.py           FastMCP server over STDIO — the "ten-line server"
    ├── mcp_server_http.py      Same server, exposed remotely over Streamable HTTP
    ├── mcp_server_lowlevel.py  Same server, written against the low-level SDK
    ├── client_example.py       Minimal STDIO client: initialize → list → call
    ├── requirements.txt
    └── .env.example
```

## The deck

Open `slides.html` in any modern browser — it's fully self-contained and works
offline. Use the arrow keys to navigate; press the slide-count overlay for the
thumbnail rail. Speaker notes are attached to every slide, and you can print /
save to PDF straight from the browser.

## Running the code

Requires Python 3.10+.

```bash
cd code
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 1 — Explore the server in the MCP Inspector

```bash
mcp dev mcp_server.py
```

Opens the Inspector in your browser. List the tools, call `add_numbers` with
`{"a": 2, "b": 3}`, and read the raw result — no model in the loop.

### 2 — Talk to it from a client

```bash
python client_example.py
```

Spawns `mcp_server.py`, runs the initialize handshake, lists the tools, and
calls `add_numbers(2, 3)`.

### 3 — See what FastMCP generates

```bash
python mcp_server_lowlevel.py
```

The identical server, but you register the `list_tools` / `call_tool` handlers
and own the schema yourself.

### 4 — Serve it remotely

```bash
uvicorn mcp_server_http:app --host 0.0.0.0 --port 8000
# server available at http://localhost:8000/mcp
```

The tool definitions never change — only how the server is *run*.

## Connecting a client to your server

**Local (STDIO)** — register by command:

```json
{
  "mcpServers": {
    "example-tools": {
      "command": "python",
      "args": ["mcp_server.py"]
    }
  }
}
```

**Remote (HTTP)** — register by URL:

```json
{
  "mcpServers": {
    "example-tools": {
      "url": "https://mcp.example.com/mcp",
      "headers": { "Authorization": "Bearer ${TOKEN}" }
    }
  }
}
```

## Notes

- The example tools are deliberately trivial (`add_numbers`, `get_time`) so the
  focus stays on the protocol, not the business logic.
- The authentication example in the deck is a **sketch** — the exact
  `TokenVerifier` / `AuthSettings` API varies across MCP SDK versions; check the
  signatures against the version you install.
- Concepts and the running example are adapted from
  `github.com/aenglander/agentic-ai-application-examples`.
