# notes-mcp

A small MCP server written in Python. It gives an AI agent two tools for working with notes:

- `list_notes` reads every saved note. It can't change anything.
- `add_note` saves a new note. It checks the input first and refuses an empty or duplicate title. It runs as a dry run by default, which returns the note it would save without writing anything. The agent has to turn `dry_run` off to actually save.

## Why I made this

I build MCP tools for Laravel and Statamic (see the [Scout](https://statamic.com/addons/mlaroy/scout) add-on). I wanted to build the same pattern outside PHP, to explore and better understand which parts come from MCP itself and which come from the framework. The pattern is to check first, preview with a dry run, and only then write.

## Run it

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run mcp dev server.py
```

That opens the MCP Inspector in your browser, where you can call both tools by hand.

Built with the official MCP Python SDK (v2).
