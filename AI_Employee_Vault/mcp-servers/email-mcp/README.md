# Email MCP Server

Model Context Protocol (MCP) server for Gmail email operations.

## Capabilities

- `send_email` - Send emails via Gmail API
- `draft_email` - Create draft emails
- `list_emails` - List/search emails
- `mark_read` - Mark emails as read
- `get_email` - Get email details

## Setup

```bash
cd mcp-servers/email-mcp
npm install
```

## Configuration

Ensure you have Gmail API credentials in:
- `../../credentials/gmail_credentials.json`
- `../../credentials/gmail_token.json` (auto-generated on first auth)

## Running

```bash
node index.js
```

## Testing

```bash
node test.js
```
