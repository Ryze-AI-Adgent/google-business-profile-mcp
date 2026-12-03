<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-business-profile-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Google Business Profile MCP and Claude Skills for Local SEO</h1>

<p align="center">Compare saved Google Business Profile details with the values the owner confirms, then see what to fix at each location.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-business-profile-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Google Business Profile MCP and Claude Skills for Local SEO workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Check listing details against owner-confirmed information | ✅ | ✅ |
| Identify review themes and draft replies | ✅ | ✅ |
| Compare action counts for matching dates | ✅ | ✅ |
| Read a connected listing directly | ❌ | ✅ |
| Pull current reviews and reply status | ❌ | ✅ |
| Read available calls, directions, clicks, and bookings from the connected profile | ❌ | ✅ |

These skills audit listings and reviews from saved data without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to speed up reporting from a connected Google Business Profile.

## Quick start

Run the command below from the extracted v1.2.0 source package with Python 3.9 or later. The [sample listing CSV](examples/data/sample-listing.csv) contains both the saved listing details and the values the owner confirmed.

```bash
python -B skills/gbp-audit/scripts/listing_check.py examples/data/sample-listing.csv
```

**Expected result.** Four differences across two locations. Oak Street has a stale booking link, Thursday hours of 08:00-17:00 instead of 09:00-17:00, and no Thanksgiving hours set. River Road shows +1 555-0142 instead of +1 555-0124. The owner has yet to confirm 15 fields.

For a comparison with website text and structured data, see the [local SEO example](examples/real-run-local-seo.md).

**In Claude.** [Install](#install) the [gbp-audit skill](skills/gbp-audit/SKILL.md), attach the same files, and ask: “Compare the listings by location against the owner-confirmed values. List the exact fields to correct and flag fields whose intended value is unknown. Use this file only.”

## Install

**Claude Code from an unpacked source ZIP.** In your terminal, run:

```bash
claude plugin marketplace add "/absolute/path/to/ryze-ai-agent-google-business-profile-mcp" --scope user --json
claude plugin install google-business-profile-skills@google-business-profile-mcp --scope user --json
claude plugin list --json
```

Use the full path to the folder containing `.claude-plugin/marketplace.json`. These commands were verified with Claude Code 2.1.333 on an unpacked v1.2.0 candidate.

**Claude Code from GitHub.** Run these at the Claude Code prompt.

```text
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-google-business-profile-mcp
/plugin install google-business-profile-skills@google-business-profile-mcp
```

From a terminal, you can also run `npx skills add Ryze-AI-Adgent/ryze-ai-agent-google-business-profile-mcp -a claude-code`.

**Claude.ai or Claude Desktop.** Zip a folder from `skills/` with `<skill>/SKILL.md` inside. Enable code execution in Claude. Open **Customize → Skills → + → Create skill → Upload a skill**. Upload one ZIP per skill.

<details>
<summary>Update the skills</summary>

In Claude Code, run `/plugin marketplace update google-business-profile-mcp`, then update the plugin in `/plugin`. In Claude.ai or Claude Desktop, upload the new ZIPs. See the [changelog](.github/CHANGELOG.md).

</details>

## Skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [Profile audit](skills/gbp-audit/SKILL.md) | “Audit my Google Business Profile.” | Listing errors, changes in calls and clicks, and a post draft |
| [Review replies](skills/review-reply/SKILL.md) | “Which Google reviews should I answer first?” | A reply queue and drafts for the first 10 reviews |
| [Local SEO audit](skills/local-seo-audit/SKILL.md) | “Do my site and Google listing match?” | Conflicting details and LocalBusiness structured data |
| [Google Maps comparison](skills/map-pack-compare/SKILL.md) | “How do I compare with the top three on Google Maps?” | Listing gaps and five fixes to start with |
| [Local AI visibility](skills/local-ai-visibility/SKILL.md) | “Do ChatGPT and Gemini get our details right?” | Wrong facts, likely sources, and fixes for your site and listings |

## Files and hosted connector

Run the file examples without connecting an account. Each skill lists the other exports or screenshots it needs.

### Connect [Ryze AI](https://www.get-ryze.ai/)

The optional hosted MCP connector lets Claude work with accounts you authorize. The offline examples use files only. Before using a connected account, check the tools and permissions in your client.

Connect your verified Google Business Profile in [Ryze](https://www.get-ryze.ai/). In Claude Code, run `/plugin install ryze-connector@google-business-profile-mcp`. In Claude.ai or Claude Desktop, add [Ryze AI from the Claude directory](https://claude.ai/directory/ryze-ai), or add `https://connector.get-ryze.ai/mcp` as a custom connector. Start a new chat. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=readme_connect_help)

## Trust

**You stay in control of changes.** Claude reads the files you provide. The review skill drafts replies for you to check before posting. Set any connected write and delete tools to **Needs approval**. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=readme_permissions)

## Limits

Provide the confirmed hours, contact details, and other business facts. Include saved pages for website checks. Map results vary by location and time, and assistant answers can vary too. See the [sample runs](tests/README.md) for examples.

## FAQ

<a name="is-there-a-google-business-profile-mcp-server-for-claude"></a>

<details>
<summary>Is there a Google Business Profile MCP server for Claude?</summary>

Yes. This repository provides the setup for the remote [Ryze AI](https://www.get-ryze.ai/) MCP connector. Connect your Business Profile in [Ryze](https://www.get-ryze.ai/) so Claude can read it. [Setup](#connect-ryze-ai)

</details>

<a name="what-should-i-send-to-audit-my-google-business-profile"></a>

<details>
<summary>What should I send to audit my Google Business Profile?</summary>

Send the listing details, the correct values for each location, recent reviews, and performance figures for two complete periods of the same length. If you connect [Ryze](https://www.get-ryze.ai/), Claude can pull the profile data.

</details>

<a name="can-claude-reply-to-google-reviews"></a>

<details>
<summary>Can Claude reply to Google reviews?</summary>

`review-reply` ranks unanswered reviews and drafts replies for you to review and post.

</details>

<a name="can-i-audit-several-locations"></a>

<details>
<summary>Can I audit several locations?</summary>

Yes. Use one set of files per location, or give Claude access to the profiles you want checked. The audit and review queue identify each location.

</details>

<a name="why-do-the-google-maps-rankings-change"></a>

<details>
<summary>Why do the Google Maps rankings change?</summary>

Google Maps results vary by search, location, and time. Use screenshots taken under the same conditions to compare results over time.

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

[Ryze AI](https://www.get-ryze.ai/) builds and maintains these skills. Support the project by starring it, sharing it, or [using it with Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-business-profile-mcp&utm_content=readme_sponsor_connect).

## Contributing

Send a small sample with personal details removed if a skill gives a wrong result. See the [contribution guide](.github/CONTRIBUTING.md).

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - SEO Claude Skills for Google Search Console](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills): Claude skills for Google Search Console audits, traffic drops, indexing, and keyword research, with optional [Ryze AI](https://www.get-ryze.ai/) access.
- [Ryze AI - Google Search Console MCP and Claude Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp): Claude skills to review Search Console traffic, queries and indexing, with an offline CSV path.
- [Ryze AI - Technical SEO Claude skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills): Claude skills to audit crawl findings, indexing, internal links and Product schema with local examples.

## License

[MIT](LICENSE)

The [local AI visibility skill](skills/local-ai-visibility/LICENSE) uses Apache-2.0. See [NOTICE](NOTICE) for credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
