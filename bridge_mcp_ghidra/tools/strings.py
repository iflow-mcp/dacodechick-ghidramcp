from mcp.server.fastmcp import FastMCP
from ..context import ghidra_context

def register_string_tools(mcp: FastMCP):
	"""Register string manipulation tools in the MCP server."""

	@mcp.tool()
	def list_strings(offset: int = 0, limit: int = 100, filter: str = None) -> list:
		"""
		List all defined strings in the program with their addresses.
		
		Args:
			offset: Pagination offset (default: 0)
			limit: Maximum number of strings to return (default: 100)
			filter: Optional filter to match within string content
			
		Returns:
			List of strings with their addresses
		"""

		params = {"offset": offset, "limit": limit}
		if filter:
			params["filter"] = filter
		return ghidra_context.http_client.safe_get("strings", params)

def inspect_memory_content(address: str, length: int = 64, detect_strings: bool = True) -> str:
    """
    Inspect memory content at a given address.

    This is a placeholder implementation for compatibility.
    The actual implementation should call the Ghidra server.

    Args:
        address: Hex address to inspect
        length: Number of bytes to inspect (default: 64)
        detect_strings: Whether to detect strings in the memory (default: True)

    Returns:
        JSON string with inspection results
    """
    import json
    result = {
        "address": address,
        "length": length,
        "content": "",
        "is_string": False,
        "printable_ratio": 0.0,
        "suggested_type": None,
        "recommendation": "Ghidra server connection required for actual inspection"
    }
    return json.dumps(result)
