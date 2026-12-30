# Building the n8n workflow

All paths below are relative to `agents/01-client-facing/`.

Workflow: **Webhook → AI Agent → Respond to Webhook**

v1 keeps the knowledge base inside the prompt (it is about 3 KB). v2 moves it to a vector store, so the eval results show whether retrieval helps.

## 1. Webhook node
- Method POST, path `tutuaba-agent`, Respond: "Using 'Respond to Webhook' node".
- Input body: `{"message": "...", "sessionId": "..."}`.

## 2. AI Agent node
- Prompt source: "Define below", text `{{ $json.body.message }}`.
- Chat model: Anthropic, Claude Sonnet, temperature 0.2. The API key lives in n8n credentials, never in this repo.
- System message: paste `n8n/system_prompt.md` (from the line down). For v1, paste `knowledge/policies.md`, `knowledge/subscriptions.md`, `knowledge/occasions.md` and `data/catalog.csv` at the end under a "Knowledge base" heading.
- Memory: Simple Memory (window buffer), session key `{{ $json.body.sessionId }}`, 10 messages.
- Tool – order lookup: a Code tool named `order_lookup` with the code in `n8n/order_lookup.js` (paste it as is). It needs the order code and the email used in the order.
- Turn on "Require specific output format" with a structured output parser for `{reply, handoff, handoff_reason}`.

## 3. Respond to Webhook
- Respond with JSON: `{{ $json.output }}`.

## 4. Run and record
1. Activate the workflow and copy the production webhook URL.
2. `export N8N_WEBHOOK_URL=...` and run `python evals/run_evals.py`.
3. Read every FAIL in `evals/results.csv`, change one thing, run again, and log each version in the README results table.

## 5. Export
Download the workflow to `n8n/workflow.json`. Before committing, search the file for `apiKey`, `token`, `password` and `credentials` and remove anything sensitive.

## v2 – retrieval
Replace the pasted knowledge base with a vector store tool (Supabase or in-memory) loaded with `knowledge/*.md` and `data/catalog.csv`, then rerun the evals and compare.
