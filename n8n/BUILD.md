# Building the n8n workflow

Workflow: **Webhook → AI Agent → Respond to Webhook**

1. **Webhook** node: POST, path `tutuaba-agent`, respond "Using Respond to Webhook node". Input: `{"message", "sessionId"}`.
2. **AI Agent** node:
   - Chat model: Anthropic (Claude), temperature 0.2. API key stored in n8n credentials, never in this repo.
   - System message: paste `n8n/system_prompt.md`.
   - Memory: Window Buffer Memory keyed on `sessionId`.
   - Tool 1 – knowledge base: a vector store tool (for example Supabase or the in-memory store) loaded with `knowledge/*.md` and `data/catalog.csv`.
   - Tool 2 – order lookup: a Code or Google Sheets tool that searches `data/orders.csv` by `order_id`.
3. **Respond to Webhook**: return the agent's JSON output `{"reply", "handoff"}`.
4. Export the workflow (Download) to `n8n/workflow.json`. Before committing, check it contains no credentials or API keys.
