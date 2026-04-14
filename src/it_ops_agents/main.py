"""CLI entry point for IT Ops Agents."""

from __future__ import annotations
from pathlib import Path
import typer
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from it_ops_agents import __version__

_PROJECT_ROOT = Path(__file__).parent.parent.parent
load_dotenv(_PROJECT_ROOT / ".env")

console = Console()
app = typer.Typer(name="it-ops", help="AI agent crew that automates IT incident response.", add_completion=False)


@app.command()
def investigate(
    service: str = typer.Argument(..., help="Service name (e.g., 'payments-api')"),
    issue: str = typer.Argument(..., help="Issue description (e.g., 'high error rate on /checkout')"),
):
    """Investigate an incident — triage, root cause analysis, and runbook generation."""
    from it_ops_agents.flow import ITOpsFlow
    from it_ops_agents.state import ITOpsFlowState
    from it_ops_agents.tools.mcp_factory import validate_environment

    if not validate_environment():
        raise typer.Exit(code=1)

    flow = ITOpsFlow()
    flow.state = ITOpsFlowState(service_name=service, issue_description=issue)

    try:
        flow.kickoff()
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted.[/yellow]")
        raise typer.Exit(code=130)
    except Exception as e:
        console.print(f"\n[red]Error: {e}[/red]")
        raise typer.Exit(code=1)

    if flow.state.is_complete:
        console.print(f"\n[bold green]Done. Report: {flow.state.output_path}[/bold green]")


@app.command()
def validate():
    """Validate your environment."""
    from it_ops_agents.tools.mcp_factory import validate_environment
    if validate_environment():
        console.print("\n[bold green]Environment is ready.[/bold green]")
    else:
        raise typer.Exit(code=1)


@app.command()
def info():
    """Show project information."""
    console.print(Panel(
        f"[bold]CrewAI MCP IT Ops Agents[/bold] v{__version__}\n\n"
        f"AI agent crew that automates IT incident response.\n"
        f"Triage, root cause analysis, and runbook generation.\n\n"
        f"[dim]Powered by CrewAI + Vinkius AI Gateway + Google Gemini[/dim]",
        border_style="blue",
    ))
    table = Table(title="Agent Pipeline", show_header=True, header_style="bold")
    table.add_column("Phase", style="bold")
    table.add_column("Agent", style="cyan")
    table.add_column("MCP Servers", style="green")
    table.add_row("1", "Incident Triager", "Jira Cloud, PagerDuty")
    table.add_row("2", "Root Cause Analyst", "Sentry, Slack")
    table.add_row("3", "Runbook Writer", "Confluence")
    console.print(table)


if __name__ == "__main__":
    app()
