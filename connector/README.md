# VibeLeads connector plugin

Find businesses and work contacts you can sell to, from your AI assistant. This plugin connects your assistant to the VibeLeads server, the same one behind the dashboard at [vibeleads.app](https://www.vibeleads.app).

```text
https://www.vibeleads.app/mcp
```

## What is inside

- `mcp.json` and `.mcp.json`: the one server address above.
- `skills/vibeleads/SKILL.md`: a short guide for the assistant (start with the "start here" tool, show the price, wait for a yes).
- Manifests for Claude (`.claude-plugin`), Codex and ChatGPT (`plugin.json`, `.codex-plugin`) and Cursor (`.cursor-plugin`).

The tools are not listed in this plugin. The server sends them live, so new VibeLeads tools appear without a plugin update.

## Install

- **Claude Code:** `/plugin marketplace add khadinakbarlabs/vibeleads`, then `/plugin install vibeleads@vibeleads-local`, then open `/mcp`, pick `vibeleads` and sign in.
- **Codex:** clone the repo, run `codex plugin marketplace add /absolute/path/to/vibeleads`, then `codex plugin add vibeleads@vibeleads-local`.
- **ChatGPT, Claude, Cursor or any MCP client:** add the address above as a remote MCP server with OAuth.

Sign in with your own Apify account in the browser. There is no key to copy.

## Cost and approval

Searches run on your own Apify account. Every paid step shows its maximum charge first and starts only after your yes. Listing your searches, reading and exporting leads, marking outcomes and cleaning lists are free. Prices: [Apify Actor page](https://apify.com/khadinakbar/vibeleads/pricing).

## No connector?

If your assistant cannot add a remote connector, use the skills plugin in [`../plugin`](../plugin) with your own `apify login`.

## Links

[Privacy](https://www.vibeleads.app/privacy) · [Terms](https://www.vibeleads.app/terms) · [Support](https://github.com/khadinakbarlabs/vibeleads/issues) · MIT licence
