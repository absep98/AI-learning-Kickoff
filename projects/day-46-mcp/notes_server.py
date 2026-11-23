from mcp.server.mcpserver import MCPServer
from pathlib import Path
from datetime import datetime


try_tools = Path(__file__).parent.parent.parent / "days"

mcp = MCPServer("notes")


@mcp.tool()
def get_time() -> str:
    """Get the current time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M")


@mcp.tool()
def read_day_note(day: int) -> str:
    """Read the learning note for one specific day number."""
    days = list(try_tools.glob(f"day-{day:02d}-*.md"))
    if not days:
        return "No note for that day"
    return days[0].read_text(encoding="utf-8")

mcp.run()