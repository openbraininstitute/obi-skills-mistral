# Open Brain Institute for Mistral Vibe

Build, simulate and analyze neuron and circuit models on the [Open Brain Institute](https://www.openbraininstitute.org) (OBI) platform from [Mistral Vibe](https://github.com/mistralai/mistral-vibe). The plugin bundles OBI's [skills](./skills/) with the hosted OBI MCP server, `obi` (`https://cell-a.openbraininstitute.org/api/agent-ts/mcp`).

You need an OBI account. Simulations and other compute are charged to the credits of your OBI project.

## Install

Clone the repository into Vibe's user plugin folder:

```bash
git clone https://github.com/openbraininstitute/obi-skills-mistral ~/.vibe/plugins/open-brain-institute
```

Then start `vibe`, or run `/reload-plugins` in a running session. The plugin appears in `/plugins` as **Open Brain Institute**.

To install it for one project only, clone it into the project's `.vibe/plugins/` folder instead. Vibe loads project plugins only in trusted folders.

To update:

```bash
git -C ~/.vibe/plugins/open-brain-institute pull
```

## Sign in

When a session starts, Vibe tells you that the plugin's `obi` server needs a sign-in. Open `/mcp`, pick the `obi` server from Open Brain Institute and log in. Your browser opens to sign in to OBI.

If the sign-in fails, add the server to `~/.vibe/config.toml` with OBI's sign-in client and log in from `/mcp` again:

```toml
[[mcp_servers]]
name = "obi"
transport = "streamable-http"
url = "https://cell-a.openbraininstitute.org/api/agent-ts/mcp"

[mcp_servers.auth]
type = "oauth"
client_id = "obi-mcp"
scopes = ["openid", "profile", "email"]
```

Vibe then uses this server instead of the plugin's and warns that it turned the plugin's `obi` server off. The skills keep working with it.

## Try it

- Which OBI Virtual Lab and project am I connected to?
- Show me which neuronal morphologies are available in my OBI project.
- Help me build and simulate a single-neuron model.

## What it sends

The plugin has no hooks, scripts or binaries. Vibe calls the OBI MCP server with your OBI sign-in. Code it runs for you runs in your OBI project's sandbox.

## Links

[Support](https://www.openbraininstitute.org/contact) · [Privacy](https://www.openbraininstitute.org/privacy) · [Terms](https://www.openbraininstitute.org/terms)

## Maintainers

Do not edit `skills/`, `assets/`, `LICENSE` or `mcp.json` here: changes are overwritten. Edit them in [`obi-skills`](https://github.com/openbraininstitute/obi-skills), which also holds the Claude and OpenAI plugins. The Google plugins live in [`obi-skills-antigravity`](https://github.com/openbraininstitute/obi-skills-antigravity).

The [sync workflow](./.github/workflows/sync.yml) copies them from `obi-skills` every hour and applies its version to `plugin.json`. To run it at once, open **Actions > Sync from obi-skills > Run workflow**. Before copying, it loads the new version with Mistral Vibe's own plugin loader ([`check_plugin.py`](./.github/scripts/check_plugin.py), with the Vibe version pinned in the workflow). It stops without changing anything if Vibe reports any issue, skips a skill or finds no MCP server. Vibe skips, for instance, a skill whose `name` is not lowercase letters, digits and hyphens or whose `description` is over 1,024 characters. Bump the pinned Vibe version when Vibe changes how it reads plugins. GitHub pauses scheduled workflows after 60 days without repository activity.

`plugin.json` (an [Agent Plugins 1.0](https://agent-plugins.org) manifest, Vibe's native format, with its `ai.mistral.vibe` extension) and this README are maintained here. If the OAuth client or scopes change in `obi-skills`, change the fallback in **Sign in** too.

To test a change, clone the branch into `~/.vibe/plugins/open-brain-institute` and check `/plugins` and `/mcp` in a new session.
