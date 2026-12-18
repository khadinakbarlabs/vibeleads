# VibeLeads: lead generation MCP server for Claude, ChatGPT, Cursor and Codex

![VibeLeads: name your buyer, get leads worth writing to](assets/vibeleads-hero.png)

VibeLeads is an open-source prospecting agent for your AI assistant. Say what you sell, or start with "I am a video editor". It finds local business leads, decision makers, companies hiring and businesses showing a buying signal, fills contact details and gives each lead a reason to reach out. You see one plan and its spending limit first. Nothing paid starts until you say yes.

The connector and playbooks are MIT-licensed. Searches use the hosted Actor on your own Apify account. Included public search uses your assistant's own web search when it has one. The web application is source-available under separate terms.

## Agent setup guide

VibeLeads comes two ways. **Use the connector first.** Use the skills plugin only when your assistant cannot add a connector.

| | Connector (main) | Skills plugin (backup) |
|---|---|---|
| What it is | The VibeLeads server at `vibeleads.app/mcp` | Skills that run the VibeLeads Actor with the Apify CLI |
| Sign-in | Browser sign-in with your Apify account | `apify login` once on your computer |
| New tools | Appear automatically from the server | Arrive with plugin updates |
| Dashboard | Your searches also show at [vibeleads.app](https://www.vibeleads.app) | Results stay in your chat and files |
| Folder | [`connector/`](connector/) | [`plugin/`](plugin/), see [SKILLS-PLUGIN.md](SKILLS-PLUGIN.md) |

**1. Copy the server URL.** Sign in with your own Apify account when prompted.

```text
https://www.vibeleads.app/mcp
```

**2. Add it to your assistant.**

| Assistant | Setup |
|---|---|
| ChatGPT | Open **Plugins → + → Add custom MCP server**, paste the URL and choose **OAuth**. In chat, type `@` and select VibeLeads. |
| Claude | Open **Settings → Connectors → Add custom connector**, paste the URL and connect your Apify account. |
| Claude Code | Install the plugin: `/plugin marketplace add khadinakbarlabs/vibeleads`, then `/plugin install vibeleads@vibeleads-local`, then open `/mcp` and sign in. Or add only the server: `claude mcp add --transport http vibeleads https://www.vibeleads.app/mcp`. |
| Codex | Clone this repo, run `codex plugin marketplace add /absolute/path/to/vibeleads`, then `codex plugin add vibeleads@vibeleads-local`. Or add only the server: `codex mcp add vibeleads --url https://www.vibeleads.app/mcp`. |
| Cursor | Add the URL as an HTTP MCP server, or import the [`connector/`](connector/) plugin folder. |
| Other remote MCP clients | Add the URL to your client's HTTP MCP settings and use OAuth. |

**3. Or let your agent set itself up.** Paste this into an agent that can edit its own MCP settings:

```text
Add a remote MCP server named "vibeleads" with the URL
https://www.vibeleads.app/mcp
Use OAuth sign-in with my Apify account. Keep any token out of chat and out of
checked-in files. When it is connected, call check_my_account and tell me who
is signed in. Then call lead_agent and ask me what I sell.
```

**4. Say your first sentence.**

> I am a web designer.

VibeLeads proposes buyer groups, plans a search with its maximum charge, and starts only after your yes. [Copy the setup prompt or client configuration](https://www.vibeleads.app/connect) · [Apify Actor and pricing](https://apify.com/khadinakbar/vibeleads)

## Watch it work

[![Watch: get clients with one prompt in Claude using VibeLeads](https://img.youtube.com/vi/fO1k08goCos/maxresdefault.jpg)](https://www.youtube.com/watch?v=fO1k08goCos)

## How it works

![One sentence in, a checked lead list out: describe, plan, approve, find, check, fill in, use](assets/vibeleads-flow.png)

1. **Describe.** Say what you sell and who buys it, or give your website.
2. **Plan.** `lead_agent` asks one question at a time, then shows where it will look and the most the search can spend.
3. **Approve.** One yes, one spending limit.
4. **Find, check, fill in.** Sources are searched side by side, repeats are joined, and emails and phones are filled cheapest step first.
5. **Use.** Read the list in chat, export a CSV or repeat a local search weekly. Your assistant drafts the first message. You send it.

## What you can ask for

![Who uses VibeLeads: one-sentence requests from agencies, sellers, recruiters, freelancers and job seekers](assets/vibeleads-usecases.png)

| Who you are | Say this | You get |
|---|---|---|
| Web designer or SEO agency | "Dentists in Austin with no website" | Local businesses with no site listed, with a score and a pitch line |
| Marketing agency | "Restaurants in Leeds rated under 4 stars" | Local businesses with rating, review count and contacts |
| Software or service seller | "Heads of sales at logistics companies in Germany" | The right people at companies, with a work email where one is found |
| Recruiter or HR tool | "Companies hiring a payroll manager" | Companies with the open job, its date and link |
| Finance, legal or insurance seller | "Companies that just raised money" | US companies with a new fundraising filing, date and link |
| Freelancer | "I am a video editor" | A ready search for public posts asking for your service |
| Sponsorship team | "Cooking channels in France" | YouTube channels by topic, country and language |
| Anyone with a list | "Add work emails to this list" | Your rows with contacts filled in and each email's status |
| Job seeker | "Remote marketing jobs" | Open roles with employer, date and application link |

## Buying signals

![Seven buying signals: hiring, new funding, news, new registrations, no website, low Google rating, public requests](assets/vibeleads-signals.png)

Ask for "buying signals" and pick one of seven: hiring for a role, just raised money (United States), in the news (companies you name), newly registered companies (some US states), no website or one that does not open, low Google rating, and public posts asking for what you sell. Every lead carries the reason, its date and a link where the source gives them.

## What comes back

![Example lead list with business name, phone, email, score and reason to reach out (sample data)](assets/vibeleads-results.png)

One row per lead: who they are, where they were found, why they fit, why to write now, and the contact details that were found. In chat, use `lead_search_status` with a list ID for prospecting or enrichment lists, and `get_leads` or `export_leads` for local lists. Use the same Apify identity in the assistant and the [results dashboard](https://vibeleads.app/workspace). The dashboard reads your saved prospect lists and Actor-run datasets. Open a list for contact coverage, filtering and CSV export. This works with either connection method. In chat, use `lead_search_status` with a list ID, offset and limit for prospecting or enrichment lists. For local lists use `get_leads` or `export_leads`. Some saved data is cleaned up after about 30 days. Export a CSV to retain a copy.

## Cost and approval

Hosted Actor searches run on your own Apify account, and Apify hosts and bills Actor execution. Review the source estimate and any additional usage before approving a paid search. A hosted call can incur platform usage even when it only returns a plan. The local planner and included host search make no new Apify run. Current prices are on the [Apify Actor page](https://apify.com/khadinakbar/vibeleads/pricing).

## Install a local connection

With Node.js 22+ and Claude Code installed, run the following once. It saves a user-level MCP connection across restarts. Open `/mcp` in Claude Code and select VibeLeads. VibeLeads opens browser sign-in with your Apify account when needed.

```sh
claude mcp add --scope user --transport stdio vibeleads -- npx --yes mcp-remote@0.16.7 "https://www.vibeleads.app/mcp"
```

For another desktop stdio client set the command to `npx` and the arguments to `["--yes","mcp-remote@0.16.7","https://www.vibeleads.app/mcp"]`. Sign in in the browser when asked. Keep any token out of chat, URLs and checked-in configuration. [Bridge documentation](https://github.com/punkpeye/mcp-remote) · [Copy the setup prompt or client configuration](https://vibeleads.app/connect)

## Plugins and skills

The skills plugin is the backup when you cannot add the connector. It keeps the identifier `vibeleads-b2b@vibeleads-local` and the `plugin/` installation path. It adds research, lead-quality review and reporting skills. Its tagged ZIPs remain available. [B2B skills and install instructions](SKILLS-PLUGIN.md) · [Release downloads](https://github.com/khadinakbarlabs/vibeleads/releases/latest)

Claude Code can also use this checkout’s project-level MCP entry. Choose either the plugin connection or the project connection to avoid registering the same server twice. To check the plugin files offline, run `node connector/tests/check-plugin.mjs`. The tools themselves come live from the server, so check the actions shown in your chat as well.

## Run the web app

The Next.js web client lives in `web/`. It includes account authentication, billing integration, the Apify workspace, application routes and Supabase migrations. [Local setup and service dependencies](web/README.md) · [VibeLeads product website](https://vibeleads.app/) · [Sign in to the workspace](https://vibeleads.app/workspace) · [Plugin licensing](LICENSE) · [Web application rights](web/NOTICE.md)

## Where it fits

VibeLeads is an alternative for teams using these products for prospecting, signal research, enrichment or fit scoring. Apollo and Clay overlap on list building and enrichment. GojiBerry overlaps on buying-signal prospecting. Xply describes social feedback workflows; that comparison is limited to signals. The web app has separate source-available terms. [Apollo](https://www.apollo.io/) · [Clay](https://www.clay.com/) · [GojiBerry](https://www.gojiberry.ai/) · [Xply](https://xply.com/) · [License scope](LICENSE)

## Seller projects

A seller project can use your website to draft a buyer profile, remember your preferences and choose between checking a saved lead and searching again. It shows the buyer’s dated request, the invited response route and actual discovery cost per usable opportunity. These features use the seller-project tool on the connected backend. Hosts with an older backend can use the included search in the current chat.

## Release archives

This checkout builds the connected VibeLeads 2.0.0 and VibeLeads B2B 0.5.4 candidates. The public downloads page shows which versions have been released. Choose a root ZIP for a host importer or a portable ZIP to extract the named plugin directory. Verify the download against `SHA256SUMS.txt`. To reproduce all four archives from a checkout, run `python3 scripts/package_distribution.py --output /absolute/path/outside-the-checkout`.
