import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer

NOTES_FILE = Path(__file__).parent / "notes.json"

mcp = MCPServer("notes")

def load_notes() -> list[dict]:
    if not NOTES_FILE.exists():
        return []
    return json.loads(NOTES_FILE.read_text())


@mcp.tool()
def list_notes() -> list[dict]:
    """List every saved note, with its title and body."""
    return load_notes()

@mcp.tool()
def add_note(title: str, body: str, dry_run: bool = True) -> dict:
    """Add a note. Call with dry_run true first to check it, then false to save."""
    notes = load_notes()
    errors = []

    if not title.strip():
        errors.append("title: a title is required.")

    if any(n["title"] == title for n in notes):
        errors.append(f'title: a note titled "{title}" already exists; choose a different title.')

    if errors:
        return {"saved": False, "errors": errors}

    note = {"title": title, "body": body}

    if dry_run:
        return {"saved": False, "dry_run": True, "note": note}

    notes.append(note)
    NOTES_FILE.write_text(json.dumps(notes, indent=2))

    return {"saved": True, "note": note}

if __name__ == "__main__":
    mcp.run()
