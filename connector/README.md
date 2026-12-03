# Ryze AI connector

This plugin adds the remote Ryze AI MCP connector to Claude Code. Claude can read listing details, reviews, posts, calls, directions and website clicks from a connected Google Business Profile. The tools depend on the platforms and workspaces you connect.

## Connect

Connect your verified profile in Ryze. After adding this repository’s marketplace in Claude Code, run:

```text
/plugin install ryze-connector@google-business-profile-mcp
```

In Claude.ai or Claude Desktop, open **Customize → Connectors**, add a custom web connector, and enter `https://connector.get-ryze.ai/mcp`. Start a new chat. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=connector_readme_claude)

## Permissions

**You stay in control of changes.** Set write and delete tools to **Needs approval**. The only write these skills allow is a new Google review reply after you confirm the exact text for that review in chat. You can remove the connector in Claude or run `/plugin uninstall ryze-connector@google-business-profile-mcp` in Claude Code. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=connector_readme_permissions)
