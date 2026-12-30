# Tutuaba e Sua – AI agent portfolio

Four AI agents for a small flower shop in Chía, Colombia, built on n8n and Claude. Each agent has its own folder with its job, limits, build notes and evals, so you can read one without the others.

> Products, orders and customers in this repository are synthetic. No real customer data, no API keys.

## The agents

| # | Agent | Job | Status |
|---|---|---|---|
| 1 | [Client-facing agent, "Raju"](agents/01-client-facing/) | Answer customer questions on products, delivery, orders and payment, and hand off anything that needs judgment | In progress: SOP, importable n8n workflow and 60 test questions ready; evals not run yet |
| 2 | [Internal agent](agents/02-internal/) | Slack copilot: morning brief, handoff triage, approvals, team questions, weekly QA | Planned |
| 3 | [Growth Analyst](agents/03-growth-analyst/) | Monday report and occasion forecasts; code computes every number, Claude explains it | Planned |
| 4 | [Revenue Recovery](agents/04-revenue-recovery/) | Find abandoned carts and unpaid orders, and draft messages a person approves | Planned |

## How they work together

```
Customer ──► 1. Client-facing ──handoff──► 2. Internal (Slack) ──► a person replies
                                               ▲
3. Growth Analyst ──numbers──► 4. Revenue Recovery ──drafts to approve
```

## Shared rules

- Agents draft and answer. Money, promises and exceptions always go to a person.
- Slow-changing text (policies, FAQ) is knowledge. Orders, stock and prices are read live through tools.
- Every change to a prompt or knowledge base is measured with a fixed question set before it goes live.
- No agent asks for card data, invents prices or pretends to be a person.

## Folder layout

```
agents/
  01-client-facing/     README, SOP, use cases, n8n workflow, knowledge base, evals
  02-internal/          README (scope and plan)
  03-growth-analyst/    README (scope and plan)
  04-revenue-recovery/  README (scope and plan)
```

## Why I built it

I lead customer success teams and build the systems they run on. At work I designed AI agents in HubSpot for re-engagement and adoption. This project shows the full loop on my own small business: define the job, build the agent, measure it, improve it.
