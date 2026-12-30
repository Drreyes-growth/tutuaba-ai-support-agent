# Agent 2 – Internal agent

[← All agents](../../README.md)

> **Job:** Give the team one place in Slack to see what needs attention, prepare handoffs and approve what goes out.

**Status:** planned. Nothing is built yet.

## Planned jobs

| Job | Trigger | A person does |
|---|---|---|
| Morning brief | Daily, 7:00 Bogotá time | Assigns the day |
| Handoff triage | New handoff ticket from agent 1 | Edits and sends the reply |
| Approvals | Draft from agent 1 or 4 | Approves, edits or rejects |
| Team questions | Mention in Slack | Checks the source |
| Weekly QA | Weekly | Approves knowledge base fixes |

## Planned stack

Slack, n8n, Claude, HubSpot and Shopify.

## Limits

- Every write to HubSpot or Shopify and every customer message needs a person's approval.
- Multi-step jobs run with a step limit and a spend cap.

## Ready to launch when

Handoff alerts and approval buttons work end to end, and five morning briefs match Shopify with no wrong number.
