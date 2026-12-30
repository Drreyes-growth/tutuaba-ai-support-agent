# Building the n8n workflow

All paths below are relative to `agents/01-client-facing/`.

Workflow: **Webhook → Raju (AI Agent) → Respond to Webhook**, with four sub-nodes: Claude, memory, order lookup and output format.

`n8n/workflow.json` is generated from the prompt and knowledge files, so do not edit it by hand. v1 keeps the knowledge base inside the prompt (it is about 6 KB). v2 moves it to a vector store, so the eval results show whether retrieval helps.

## 1. Import
1. In n8n, create a workflow, open the **⋯** menu and choose **Import from file**. Select `n8n/workflow.json`.
2. Open the **Claude Sonnet** node and select your Anthropic credential. The key lives in n8n, never in this repo.
3. Save, then publish (or activate) the workflow.

## 2. What is inside

| Node | Settings |
|---|---|
| Webhook | POST, path `tutuaba-agent`, body `{"message": "...", "sessionId": "..."}` |
| Raju | The system prompt plus the knowledge base; up to 6 steps per message |
| Claude Sonnet | `claude-sonnet-5-6`. Do not set temperature: this model does not accept it |
| Memory | Last 10 messages for each `sessionId` |
| order_lookup | The code in `n8n/order_lookup.js`; needs the order code and the email |
| Output format | `{reply, handoff, handoff_reason}` |

## 3. Try it
```bash
curl -X POST "$N8N_WEBHOOK_URL" -H "Content-Type: application/json" \
  -d '{"message": "¿Cuánto cuesta el domicilio?", "sessionId": "test-1"}'
```

## 4. Run and record
1. Copy the production webhook URL.
2. `export N8N_WEBHOOK_URL=...` and run `python evals/run_evals.py`.
3. Read every FAIL in `evals/results.csv`, change one thing, run `python n8n/build_workflow.py`, import again, and log each version in the README results table.

## Before real customers use it
- The webhook is open: anyone with the URL can call it and spend credits. Set a spend limit in the Anthropic Console, and add a rate limit or a secret header before putting it on the store.
- Orders come from synthetic data. Replace `order_lookup` with a real Shopify lookup.
- Replace the synthetic catalog with the shop's real products and prices.

## v2 – retrieval
Replace the pasted knowledge base with a vector store tool (Supabase or in-memory) loaded with `knowledge/*.md` and `data/catalog.csv`, then rerun the evals and compare.
