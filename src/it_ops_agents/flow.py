"""Flow orchestration — IT ops pipeline."""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

from crewai.flow.flow import Flow, listen, start
from rich.console import Console
from rich.panel import Panel

from it_ops_agents.crew import ITOpsCrew
from it_ops_agents.state import ITOpsFlowState

console = Console()
OUTPUT_DIR = Path(__file__).parent.parent.parent / "output"


class ITOpsFlow(Flow[ITOpsFlowState]):

    @start()
    def initialize(self):
        console.print(Panel(
            f"[bold green]Starting IT Ops Analysis[/bold green]\n\n"
            f"  Service: [bold]{self.state.service_name}[/bold]\n"
            f"  Issue: [bold]{self.state.issue_description[:80]}...[/bold]\n\n"
            f"  [dim]Using CrewAI + Vinkius AI Gateway + Google Gemini[/dim]",
            title="[bold]IT Ops Agents[/bold]", border_style="green",
        ))

    @listen(initialize)
    def run_ops_crew(self):
        console.print("\n[bold yellow]Launching crew...[/bold yellow]\n")
        result = ITOpsCrew().crew().kickoff(inputs={
            "service_name": self.state.service_name,
            "issue_description": self.state.issue_description,
        })
        self.state.report_markdown = result.raw
        self.state.triage_raw = str(result.tasks_output[0]) if len(result.tasks_output) > 0 else ""
        self.state.rca_raw = str(result.tasks_output[1]) if len(result.tasks_output) > 1 else ""

    @listen(run_ops_crew)
    def export_report(self):
        slug = re.sub(r"[^a-z0-9]+", "-", self.state.service_name.lower()).strip("-")
        ts = datetime.now().strftime("%Y%m%d-%H%M")
        filename = f"{slug}-incident-{ts}.md"
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        output_path = OUTPUT_DIR / filename

        report = (
            f"---\ntitle: \"{self.state.service_name} — Incident Response Report\"\n"
            f"service: \"{self.state.service_name}\"\n"
            f"generated: \"{datetime.now().isoformat()}\"\n"
            f"generator: crewai-mcp-it-ops-agents\nmcps_used: 5\n"
            f"llm: gemini-2.0-flash\n---\n\n{self.state.report_markdown}"
        )

        output_path.write_text(report, encoding="utf-8")
        self.state.output_path = str(output_path)
        self.state.is_complete = True

        console.print(Panel(
            f"[bold green]Incident report generated.[/bold green]\n\n"
            f"  File: [bold]{output_path}[/bold]\n"
            f"  Agents: 3 | MCP Servers: 5\n"
            f"  Powered by Google Gemini + Vinkius AI Gateway",
            title="[bold]Output[/bold]", border_style="green",
        ))
