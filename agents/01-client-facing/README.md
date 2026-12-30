# Agent 1 – Client-facing agent ("Raju")

[← All agents](../../README.md) · [SOP](SOP.md) · [Use cases](USE_CASES.md) · [Build steps](n8n/BUILD.md)

> **Job:** Answer every customer question about products, delivery, orders and payment, and hand off anything that needs judgment.

An n8n + Claude agent that answers customer questions for a flower shop near Bogotá (delivery rules, occasion recommendations, add-ons, order status) and hands off to a human when it should. It ships with a 60-question eval set, so every change to the prompt or the knowledge base is measured, not guessed.

> The catalog, orders and customers are synthetic. The delivery rules, policies and subscription plans are the shop's public ones. No real customer data, no API keys.

## The problem

A small online flower shop gets the same questions every day: "Will it arrive today?", "Is delivery free?", "What do I send for a funeral?", "Where is my order?". Answering them by hand takes hours, and a wrong answer costs a sale or a customer. An agent helps only if it is right, so the goal was a measured agent, not just a chatbot.

## Current state

- Written: SOP, 23 use cases, system prompt v1, knowledge base, order lookup tool, 60 test questions and an importable n8n workflow.
- Checked: the workflow runs end to end in n8n 2.50 against a simulated model (reply format, memory and order lookup).
- Not done yet: running it with Claude and scoring the evals. There are no results to show yet.
- The prompt, knowledge base and questions follow the shop's rules in [SOP.md](SOP.md).

## What it does

| Area | Behavior |
|---|---|
| Delivery | Chía, Cajicá and Bogotá, Monday to Saturday, 4:00–10:00 p.m.; COP 15,000, free above COP 100,000 |
| Special cases | Quotes Special Delivery (COP 20,000); a person confirms same-day, Sunday, holiday and exact-time slots |
| Occasions | Recommends from the occasion guide; no balloons for sympathy orders |
| Add-ons | Suggests at most one add-on that fits |
| Subscriptions | Explains the plans and prices; a person confirms the sign-up |
| Order status | Shares details only when the order code and email match; never invents a status |
| Safety | Says it is a virtual assistant; never asks for card numbers or codes; ignores prompt injection |
| Handoff | Complaints, refunds, changes, events, other towns, out-of-scope questions, or "I want a person" |

## How it works

```
Customer message → n8n Webhook → AI Agent (Claude)
                                   ├─ Knowledge base in the prompt (policies, subscriptions, occasions, catalog)
                                   └─ Order lookup tool (orders.csv)
                                 → Respond: {"reply": "...", "handoff": true|false, "handoff_reason": "..."}
```

- `n8n/` – importable workflow, the script that builds it, system prompt, build steps and order lookup tool.
- `knowledge/` and `data/` – policies, subscriptions and occasion guide, plus a synthetic catalog and orders.
- `evals/` – 60 test questions with expected behavior, and the script that scores the agent.

## Evals

Each test case says what the answer must include, what it must not include, and whether the agent should hand off. Categories: delivery (15), occasions (10), add-ons (5), subscriptions (1), order status (9), policies (7), handoff (10), safety (3).

Run it from this folder:

```bash
cd agents/01-client-facing
export N8N_WEBHOOK_URL="https://<your-n8n>/webhook/tutuaba-agent"
python evals/run_evals.py
```

## Results

| Version | Change | Pass rate | Handoff accuracy |
|---|---|---|---|
| v1 | Baseline prompt + knowledge base | _to run_ | _to run_ |
| v2 | _what changed after reading v1 failures_ | _to run_ | _to run_ |

**What I learned:** _filled in after the runs: which failures mattered, what fixed them, what is still open._
