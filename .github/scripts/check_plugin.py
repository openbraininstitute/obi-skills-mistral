"""Load a plugin folder with Mistral Vibe's own plugin loader.

Usage: python check_plugin.py PLUGIN_DIR

Fails unless Vibe loads the plugin with every skills/*/SKILL.md as a skill, at
least one MCP server, and no warning or error.
"""

from __future__ import annotations

from pathlib import Path
import shutil
import sys
import tempfile

from vibe.core.plugins import PluginResolver, user_facing_issues


def main() -> int:
    plugin = Path(sys.argv[1]).resolve()
    expected = sorted(p.parent.name for p in plugin.glob("skills/*/SKILL.md"))
    failed = False

    def error(message: str) -> None:
        nonlocal failed
        failed = True
        # A workflow annotation is one line: GitHub decodes %0A as a newline.
        print("::error::" + message.replace("%", "%25").replace("\n", "%0A"))

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve() / "plugins"
        root.mkdir()
        shutil.copytree(plugin, root / plugin.name)
        resolver = PluginResolver(user_roots=[root], data_root_base=Path(tmp) / "data")
        resolved = resolver.resolve()

        for issue in user_facing_issues(resolver._issues):
            where = Path(issue.file).resolve().as_posix().removeprefix(f"{root / plugin.name}/")
            error(f"{where}: {issue.message}")

        statuses = [(p.descriptor.name if p.descriptor else "?", p.status) for p in resolved.installed]
        if [status for _, status in statuses] != ["loaded"]:
            error(f"Vibe did not load the plugin: {statuses}")

        loaded = sorted(name.split(":", 1)[-1] for name in resolved.skills)
        if not expected:
            error("No skills found")
        for name in sorted(set(expected) - set(loaded)):
            error(f"skills/{name}/SKILL.md was not loaded as a skill named {name!r}")
        if not resolved.mcp_servers:
            error("Vibe found no MCP server in mcp.json")

        for server in resolved.mcp_servers:
            print(f"MCP server {server.source_id}: {server.server.transport} {server.server.url}")
        print(f"{len(loaded)} skills loaded")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
