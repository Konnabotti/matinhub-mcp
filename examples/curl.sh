#!/usr/bin/env bash
# Minimal MCP handshake over streamable HTTP. Anonymous: free tools only.
set -euo pipefail

URL="https://api.matinhub.com/mcp"
AUTH=(-H "Content-Type: application/json" -H "Accept: application/json, text/event-stream")

curl -sS "$URL" "${AUTH[@]}" -d '{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-06-18",
    "capabilities": {},
    "clientInfo": { "name": "curl", "version": "0" }
  }
}' | jq -r '.result.serverInfo.name'

curl -sS "$URL" "${AUTH[@]}" -d '{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "search_companies",
    "arguments": { "query": "Apple", "limit": 3 }
  }
}' | jq -r '.result.content[0].text'

# Paid tools answer 401 for anonymous callers; either sign in with OAuth or add
# the header below with a key from https://www.matinhub.com/account/api
#   -H "Authorization: Bearer ik_..."
