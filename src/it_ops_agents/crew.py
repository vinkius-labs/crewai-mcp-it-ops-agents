"""Crew definition — 3-agent IT ops team."""

from __future__ import annotations

import os

from crewai import Agent, Crew, LLM, Process, Task
from crewai.project import CrewBase, agent, crew, task

from it_ops_agents.tools.mcp_factory import get_analysis_mcps, get_knowledge_mcps, get_triage_mcps


@CrewBase
class ITOpsCrew:
    """IT Ops Crew — 3 agents, 5 MCP servers."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self):
        self.gemini_llm = LLM(model="gemini/gemini-2.0-flash", api_key=os.getenv("GEMINI_API_KEY"))

    @agent
    def incident_triager(self) -> Agent:
        return Agent(config=self.agents_config["incident_triager"], llm=self.gemini_llm, mcps=get_triage_mcps())

    @agent
    def root_cause_analyst(self) -> Agent:
        return Agent(config=self.agents_config["root_cause_analyst"], llm=self.gemini_llm, mcps=get_analysis_mcps())

    @agent
    def runbook_writer(self) -> Agent:
        return Agent(config=self.agents_config["runbook_writer"], llm=self.gemini_llm, mcps=get_knowledge_mcps())

    @task
    def triage_incident(self) -> Task:
        return Task(config=self.tasks_config["triage_incident"])

    @task
    def analyze_root_cause(self) -> Task:
        return Task(config=self.tasks_config["analyze_root_cause"])

    @task
    def create_runbook(self) -> Task:
        return Task(config=self.tasks_config["create_runbook"])

    @crew
    def crew(self) -> Crew:
        return Crew(agents=self.agents, tasks=self.tasks, process=Process.sequential, verbose=True)
