# Tutuaba e Sua – AI customer support agent with evals

An n8n + Claude agent that answers customer questions for a Bogotá flower shop (delivery cutoffs, occasion recommendations, add-ons, order status) and hands off to a human when it should. It ships with a 50-question eval set, so every change to the prompt or the knowledge base is measured, not guessed.

> All data in this repository (products, prices, orders, customers) is synthetic. No real customer data, no API keys.

## The problem

A small online flower shop gets the same questions every day: "Will it arrive today?", "Is delivery free?", "What do I send for a funeral?", "Where is my order?". Answering them by hand takes hours, and a wrong answer costs a sale or a customer. An agent helps only if it is right, so the goal was a measured agent, not just a chatbot.

## What it does

| Area | Behavior |
|---|---|
| Delivery | Same-day only before 12:00 Bogotá time; free delivery from COP 150,000; never promises an exact time |
| Occasions | Recommends from the occasion guide; no balloons for sympathy orders |
| Add-ons | Suggests at most one add-on that fits |
| Order status | Asks for the order code, looks it up, never invents a status |
| Safety | Never asks for card numbers or SMS codes; ignores prompt injection |
| Handoff | Complaints, refunds, large events, out-of-scope questions, or "I want a person" |

## How it works

```
Customer message → n8n Webhook → AI Agent (Claude)
                                   ├─ Knowledge base tool (policies, occasions, catalog)
                                   └─ Order lookup tool (orders.csv)
                                 → Respond: {"reply": "...", "handoff": true|false, "handoff_reason": "..."}
```

- `n8n/` – system prompt, build steps and the exported workflow.
- `knowledge/` and `data/` – the synthetic knowledge base, catalog and orders.
- `evals/` – 50 test questions with expected behavior, and the script that scores the agent.

## Evals

Each test case says what the answer must include, what it must not include, and whether the agent should hand off. Categories: delivery (10), occasions (10), add-ons (5), order status (8), policies (7), handoff and safety (10).

```bash
export N8N_WEBHOOK_URL="https://<your-n8n>/webhook/tutuaba-agent"
python evals/run_evals.py
```

## Results

| Version | Change | Pass rate | Handoff accuracy |
|---|---|---|---|
| v1 | Baseline prompt + knowledge base | _to run_ | _to run_ |
| v2 | _what changed after reading v1 failures_ | _to run_ | _to run_ |

**What I learned:** _filled in after the runs: which failures mattered, what fixed them, what is still open._

## Why I built it

I lead customer success teams and build the systems they run on. At work I designed AI agents in HubSpot for re-engagement and adoption. This project shows the full loop on my own small business: define the job, build the agent, measure it, improve it.
