# MatinHub MCP server

Read-only Model Context Protocol access to MatinHub's insider-transaction and
US financials dataset: insider trades across 14 regulated markets (US SEC Form
4 plus 13 European MAR Article 19 registers), normalized to one schema with USD
values, plus US SEC statements and ratios.

- **Endpoint:** `https://api.matinhub.com/mcp` (streamable HTTP, plain JSON,
  stateless)
- **Docs:** https://www.matinhub.com/docs/mcp
- **OpenAPI for the REST twin:** https://api.matinhub.com/openapi.json
- **Registry name:** `com.matinhub/insider-data`

## Connect

Add `https://api.matinhub.com/mcp` as a custom connector in Claude, ChatGPT,
Cursor, VS Code or any MCP client.

### OAuth (recommended)

No key to copy. Free tools work anonymously; the first paid tool call returns
`401` with the OAuth discovery document, the client opens a sign-in prompt, and
after you approve it retries the same call with a token. Access can be revoked
under **Account → Connected apps** on matinhub.com.

### API key

Send `Authorization: Bearer ik_...` on every request. Create a key at
https://www.matinhub.com/account/api.

### Claude Desktop / Cursor

```json
{
  "mcpServers": {
    "matinhub": {
      "type": "http",
      "url": "https://api.matinhub.com/mcp",
      "headers": { "Authorization": "Bearer ik_..." }
    }
  }
}
```

Omit `headers` to use OAuth instead.

## Tools

Twenty read-only tools. Highlights:

| Tool | What it returns |
| --- | --- |
| `search_companies` | Resolve a company name to a ticker |
| `get_company_insider_activity` | Aggregated buys/sells and top insiders |
| `get_notable_trades` | Largest recent buys and sells |
| `get_market_statistics` | Market-wide totals |
| `get_market_flows` | Sector and index flows |
| `get_insider_profile` | One insider's history |
| `get_company_financials_summary` | Latest US financial snapshot |
| `get_insider_transactions` | Row-level transactions (paid) |
| `get_company_filings` | Filings with corrections (paid) |
| `get_financial_history` | One series per metric (paid) |
| `get_financial_ratios` | ROIC, ROE, margins, multiples (paid) |
| `screen_financials` | Multi-year screens (paid) |

Every response carries an `as_of` date and a citation URL.

## Coverage

United States, United Kingdom, Germany, France, Netherlands, Italy, Spain,
Sweden, Greece, Finland, Norway, Denmark, Belgium and Switzerland. Insider data
refreshes about every two hours; US financials once a day. Filed prices are
authoritative (the market close is only substituted when the filed price is more
than 50% away from it).

## Licence

The MCP metadata and example code in this repository are MIT licensed. The data
is served under the MatinHub terms: https://www.matinhub.com/terms. Public
regulatory filings; not investment advice.
