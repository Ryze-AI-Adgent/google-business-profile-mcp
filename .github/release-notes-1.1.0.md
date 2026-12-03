# Google Business Profile MCP and Claude skills 1.1.0

- Audit a profile, draft Google review replies, compare Maps listings, check local SEO, and trace wrong facts in assistant answers.
- Connect Ryze so Claude can read the profile data and use Search Console or GA4 where the check calls for them. Each skill also lists what to send by hand.
- **No change on its own.** Only the review skill can post a reply, one at a time after you confirm the exact text for that review. Keep scheduled checks read-only.
- See the five offline runs in [examples](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-business-profile-mcp/blob/main/examples/README.md).

## Update

- **Claude Code.** Run `/plugin marketplace update google-business-profile-mcp`, then update the plugin in `/plugin`.
- **Claude.ai or Claude Desktop.** Upload each new skill ZIP under **Customize → Skills**.
- **Gemini CLI.** Run `gemini extensions update google-business-profile-mcp`.
- **Skills CLI.** Run `npx skills update`.

[Full changelog](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-business-profile-mcp/blob/main/.github/CHANGELOG.md) · [Connect Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=release_notes_1_1_0)
