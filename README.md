# CrewAI MCP IT Ops Agents

**A multi-agent system that automates IT incident response — ticket triage, root cause analysis, and runbook generation — powered by CrewAI, Google Gemini, and 5 production MCP servers from the [Vinkius AI Gateway](https://vinkius.com).**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)

---

## The Bottleneck in Small IT Teams

Small engineering teams face a fundamental problem: when an incident hits at 3 AM, the on-call engineer is often someone who has never touched the affected service. They spend the first 30 minutes just figuring out what is broken — searching Jira for similar tickets, checking PagerDuty for related alerts, scrolling through Slack for context from the team, and digging through Confluence for the runbook that may or may not exist.

**This project automates that first 30 minutes.** Three AI agents handle incident triage, root cause analysis, and runbook creation in a single run. They connect to the tools your team already uses — Jira, PagerDuty, Sentry, Slack, and Confluence — through the [Model Context Protocol (MCP)](https://modelcontextprotocol.io), pulling real data instead of guessing.

The result is an incident response document that gives the on-call engineer everything they need: what is broken, why it is broken, and exactly how to fix it.

---

## How It Works

### Phase 1 — Incident Triage

The first agent searches for context. It connects to two MCP servers:

- **Jira Cloud** for related tickets — open issues, recently resolved incidents, known bugs tagged with this service
- **PagerDuty** for active alerts, recent incidents, on-call schedules, and escalation policies

It classifies priority (P1-P4) based on blast radius and business impact, and flags if this is a recurring issue with a known fix.

### Phase 2 — Root Cause Analysis

The second agent performs forensics. It connects to two MCP servers:

- **Sentry** for error patterns, exception rates, stack traces, and error spikes that correlate with the incident timeline
- **Slack** for deployment mentions, config changes, and engineering discussions that provide context

It builds a chronological timeline and correlates Sentry errors with Slack deployment messages to determine whether a recent change is the likely cause.

### Phase 3 — Runbook Generation

The third agent creates the runbook. It connects to one MCP server:

- **Confluence** for existing service documentation, architecture guides, and past runbooks

It produces a step-by-step troubleshooting guide with exact commands, expected outputs, fallback steps, escalation paths, and prevention measures — written for someone who has never touched the service before.

---

## Only 5 MCP Servers Required

| MCP Server | Agent | Purpose |
|---|---|---|
| [jira-cloud-mcp](https://vinkius.com/en/apps/jira-cloud-mcp) | Incident Triager | Tickets, issues, past incidents |
| [pagerduty-mcp](https://vinkius.com/en/apps/pagerduty-mcp) | Incident Triager | Active alerts, on-call schedules |
| [sentry-mcp](https://vinkius.com/en/apps/sentry-mcp) | Root Cause Analyst | Errors, stack traces, error rates |
| [slack-mcp](https://vinkius.com/en/apps/slack-mcp) | Root Cause Analyst | Deployment mentions, team context |
| [confluence-mcp](https://vinkius.com/en/apps/confluence-mcp) | Runbook Writer | Service docs, architecture guides |

All hosted on the [Vinkius AI Gateway](https://vinkius.com). Deploy each one in under a minute.

### Want to Extend?

The [Vinkius AI Gateway](https://vinkius.com) offers additional ops MCP servers:

- [datadog-mcp](https://vinkius.com/en/apps/datadog-mcp) — metrics, dashboards, APM traces
- [opsgenie-mcp](https://vinkius.com/en/apps/opsgenie-mcp) — alternative to PagerDuty
- [servicenow-mcp](https://vinkius.com/en/apps/servicenow-mcp) — enterprise ITSM
- [linear-mcp](https://vinkius.com/en/apps/linear-mcp) — alternative to Jira
- [uptimerobot-mcp](https://vinkius.com/en/apps/uptimerobot-mcp) — uptime monitoring
- [pingdom-mcp](https://vinkius.com/en/apps/pingdom-mcp) — synthetic monitoring
- [freshdesk-mcp](https://vinkius.com/en/apps/freshdesk-mcp) — customer support tickets
- [notion-mcp](https://vinkius.com/en/apps/notion-mcp) — alternative knowledge base

Browse the full catalog of **2,600+ production-ready MCP servers** at [vinkius.com/en/categories](https://vinkius.com/en/categories).

---

## Getting Started

### Installation

```bash
git clone https://github.com/vinkius-labs/crewai-mcp-it-ops-agents.git
cd crewai-mcp-it-ops-agents
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

### Configuration

```bash
cp .env.example .env
# Add your Gemini API key and 5 Vinkius MCP URLs
```

### Usage

```bash
# Validate
it-ops validate

# Investigate an incident
it-ops investigate "payments-api" "Error rate spiked to 15% on /checkout endpoint"

# Database issue
it-ops investigate "user-db" "Connection pool exhausted, queries timing out after 30s"

# Auth service
it-ops investigate "auth-service" "Users unable to log in, getting 503 errors"
```

---

## Generated Report Structure

| Section | Content |
|---|---|
| Triage Summary | Priority, related tickets, historical matches |
| Root Cause Analysis | Probable cause, evidence, error patterns, timeline |
| Blast Radius | Affected users, endpoints, and services |
| Runbook | Step-by-step commands with expected outputs |
| Escalation Path | Who to contact if the runbook does not resolve |
| Prevention | Measures to prevent recurrence |

---

## Technical Details

- **Framework:** [CrewAI](https://crewai.com) with Flows and `@CrewBase`
- **LLM:** Google Gemini 2.0 Flash (free tier compatible)
- **State:** Pydantic — `IncidentSummary`, `RootCauseAnalysis`, `Runbook`
- **CLI:** Typer with Rich console output

---

## FAQ

### What is MCP?

The Model Context Protocol is an open standard for connecting AI to external tools. See [modelcontextprotocol.io](https://modelcontextprotocol.io).

### Can I use Linear instead of Jira?

Yes. Replace `jira-cloud-mcp` with [linear-mcp](https://vinkius.com/en/apps/linear-mcp) in the config.

### Does this replace my on-call engineer?

No. It accelerates them. Instead of spending 30 minutes gathering context, they get a pre-built incident report and can jump straight to resolution.

---

## Contributing

Please read the [Contributing Guide](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).

---

Built by [Vinkius Labs](https://vinkius.com) with [CrewAI](https://crewai.com) and the [Vinkius AI Gateway](https://vinkius.com).
