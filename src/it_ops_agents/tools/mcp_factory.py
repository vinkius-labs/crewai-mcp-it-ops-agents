"""MCP Server Factory."""

from __future__ import annotations

import os
from pathlib import Path

import yaml
from rich.console import Console

console = Console()
_CONFIG_DIR = Path(__file__).parent.parent / "config"
_MCP_REGISTRY = _CONFIG_DIR / "mcp_servers.yaml"


def _load_registry() -> dict:
    with open(_MCP_REGISTRY) as f:
        return yaml.safe_load(f)


def _get_mcp_urls(group: str) -> list[str]:
    registry = _load_registry()
    urls = []
    for server in registry.get(group, []):
        url = os.getenv(server["env_var"])
        if not url or "REPLACE_ME" in url:
            console.print(f"  [yellow]! {server['name']}:[/yellow] [dim]{server['env_var']} not configured[/dim]")
            continue
        urls.append(url)
        console.print(f"  [green]+ {server['name']}:[/green] [dim]connected[/dim]")
    return urls


def get_triage_mcps() -> list[str]:
    console.print("\n[bold blue]Loading Triage MCP Servers...[/bold blue]")
    return _get_mcp_urls("triage")


def get_analysis_mcps() -> list[str]:
    console.print("\n[bold magenta]Loading Analysis MCP Servers...[/bold magenta]")
    return _get_mcp_urls("analysis")


def get_knowledge_mcps() -> list[str]:
    console.print("\n[bold cyan]Loading Knowledge MCP Servers...[/bold cyan]")
    return _get_mcp_urls("knowledge")


def validate_environment() -> bool:
    console.print("\n[bold]Validating environment...[/bold]\n")
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key or gemini_key == "your_gemini_api_key_here":
        console.print("[red]x GEMINI_API_KEY not configured[/red]")
        return False
    console.print("[green]+ GEMINI_API_KEY configured[/green]")
    registry = _load_registry()
    all_ok = True
    for group, servers in registry.items():
        n = sum(1 for s in servers if os.getenv(s["env_var"], "") and "REPLACE_ME" not in os.getenv(s["env_var"], ""))
        if n == 0:
            console.print(f"[red]x No MCP servers for '{group}'[/red]")
            all_ok = False
        else:
            console.print(f"[green]+ {group}: {n}/{len(servers)} configured[/green]")
    return all_ok
