"""Pydantic state models for the IT ops flow."""

from __future__ import annotations

from pydantic import BaseModel, Field


class IncidentSummary(BaseModel):
    """Summary of an active incident or ticket."""

    ticket_id: str = ""
    title: str = ""
    priority: str = ""
    status: str = ""
    reporter: str = ""
    assigned_to: str = ""
    created_at: str = ""
    affected_service: str = ""
    description: str = ""
    related_tickets: list[str] = Field(default_factory=list)


class RootCauseAnalysis(BaseModel):
    """Root cause analysis for an incident."""

    probable_cause: str = ""
    evidence: list[str] = Field(default_factory=list)
    error_patterns: list[str] = Field(default_factory=list)
    affected_components: list[str] = Field(default_factory=list)
    timeline: list[str] = Field(default_factory=list)
    slack_mentions: list[str] = Field(default_factory=list)
    severity_assessment: str = ""
    blast_radius: str = ""


class RunbookStep(BaseModel):
    """A step in a troubleshooting runbook."""

    step_number: int = 0
    action: str = ""
    command: str = ""
    expected_result: str = ""
    if_fails: str = ""


class Runbook(BaseModel):
    """A complete troubleshooting runbook."""

    title: str = ""
    category: str = ""
    estimated_resolution_time: str = ""
    prerequisites: list[str] = Field(default_factory=list)
    steps: list[RunbookStep] = Field(default_factory=list)
    escalation_path: str = ""
    prevention_measures: list[str] = Field(default_factory=list)


class ITOpsFlowState(BaseModel):
    """Full state for the IT ops pipeline."""

    # Input
    service_name: str = ""
    issue_description: str = ""

    # Phase 1 — Triage
    incidents: list[IncidentSummary] = Field(default_factory=list)
    triage_raw: str = ""

    # Phase 2 — Root Cause
    rca: RootCauseAnalysis = Field(default_factory=RootCauseAnalysis)
    rca_raw: str = ""

    # Phase 3 — Runbook
    runbook: Runbook = Field(default_factory=Runbook)
    report_markdown: str = ""

    # Metadata
    is_complete: bool = False
    output_path: str = ""
