"""Call the MatinHub MCP server from Python (standard library only).

Anonymous calls reach the free tools. Set MATINHUB_API_KEY to also call paid
tools, or use OAuth in an MCP-capable client instead of a scripted call.
"""

from __future__ import annotations

import json
import os
import urllib.request

URL = "https://api.matinhub.com/mcp"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
}


def rpc(payload: dict) -> dict:
    headers = dict(HEADERS)
    key = os.environ.get("MATINHUB_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"
    request = urllib.request.Request(
        URL, data=json.dumps(payload).encode(), headers=headers
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode())


def main() -> None:
    init = rpc(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "python-example", "version": "0"},
            },
        }
    )
    print("connected to", init["result"]["serverInfo"]["name"])

    call = rpc(
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "get_company_insider_activity",
                "arguments": {"ticker": "AAPL", "window_days": 90},
            },
        }
    )
    print(call["result"]["content"][0]["text"])


if __name__ == "__main__":
    main()
