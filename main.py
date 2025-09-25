"""
FastMCP quickstart example.

cd to the `examples/snippets/clients` directory and run:
    uv run server fastmcp_quickstart stdio
"""

from mcp.server.fastmcp import FastMCP
import os

# Create an MCP server
mcp = FastMCP("AI Sticky Notes")


NOTES_FILE = os.path.join(os.path.dirname(__file__), "notes.txt")

def ensure_file():
    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "w") as f:
            f.write("")

@mcp.tool()
def add_note(message: str) -> str:
    """
    Append a new note to the sticky note file.

    Args:
        message (str): The note content to be added.

    Returns:
        str: A confirmation message.
    """
    ensure_file()
    with open(NOTES_FILE, "a") as f:
        f.write(message + "\n")
    return "Note saved!"



@mcp.tool()
def read_notes() -> str:
    """
    Read and return all notes from the sticky note file.

    Returns:
        str: The content of the sticky note file.
    """
    ensure_file()
    with open(NOTES_FILE, "r") as f:
        content = f.read().strip()
        return content or "No notes found."



@mcp.resource("notes://latest")
def get_latest_note() -> str:
    ensure_file()
    with open(NOTES_FILE, "r") as f:
        lines = f.readlines()
        return lines[-1].strip() if lines else "No notes found."



@mcp.prompt()
def notes_summary_prompt() -> str:
    """
    Generate a summary of the notes.

    Returns:
        str: A summary of the notes.
    """
    ensure_file()
    with open(NOTES_FILE, "r") as f:
        content = f.read().strip()
        if not content:
            return "No notes found."

        return f"Summarize the following notes:\n{content}"