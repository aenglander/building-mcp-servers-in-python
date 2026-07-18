"""
Simple example tools for MCP demonstrations.

The tool *logic* lives here, decoupled from any framework, so the same
functions can be exposed via FastMCP, the low-level SDK, or called directly.
"""


def add_numbers(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


def get_time() -> str:
    """Get the current time."""
    from datetime import datetime
    return datetime.now().strftime("%I:%M %p")
