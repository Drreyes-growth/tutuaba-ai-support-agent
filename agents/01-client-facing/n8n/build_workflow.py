"""Build n8n/workflow.json from the prompt, knowledge base and order lookup tool.

Usage (from agents/01-client-facing):
    python n8n/build_workflow.py

Edit the source files, run this, and import the result in n8n. The file holds no credentials.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = "claude-sonnet-5-6"
KNOWLEDGE = ["knowledge/policies.md", "knowledge/subscriptions.md", "knowledge/occasions.md", "data/catalog.csv"]
SCHEMA = {
    "type": "object",
    "properties": {
        "reply": {"type": "string", "description": "The answer to the customer"},
        "handoff": {"type": "boolean", "description": "True when a person must continue"},
        "handoff_reason": {"type": "string", "description": "One line, or empty"},
    },
    "required": ["reply", "handoff", "handoff_reason"],
}


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8").strip()


def system_message() -> str:
    prompt = read("n8n/system_prompt.md").split("\n---\n", 1)[1].strip()
    kb = "\n\n".join(f"### {Path(p).name}\n{read(p)}" for p in KNOWLEDGE)
    # The leading "=" makes n8n evaluate the Bogotá time expression.
    return f"={prompt}\n\n## Knowledge base\n\n{kb}\n"


def node(id_, name, type_, version, position, parameters, **extra):
    return {"id": id_, "name": name, "type": type_, "typeVersion": version,
            "position": position, "parameters": parameters, **extra}


LC = "@n8n/n8n-nodes-langchain."
nodes = [
    node("webhook", "Webhook", "n8n-nodes-base.webhook", 2, [0, 0],
         {"httpMethod": "POST", "path": "tutuaba-agent", "responseMode": "responseNode", "options": {}},
         webhookId="tutuaba-agent"),
    node("agent", "Raju", LC + "agent", 2, [240, 0],
         {"promptType": "define", "text": "={{ $json.body.message }}", "hasOutputParser": True,
          "options": {"systemMessage": system_message(), "maxIterations": 6}}),
    node("respond", "Respond to Webhook", "n8n-nodes-base.respondToWebhook", 1.4, [680, 0],
         {"respondWith": "json", "responseBody": "={{ JSON.stringify($json.output) }}", "options": {}}),
    node("model", "Claude Sonnet", LC + "lmChatAnthropic", 1.3, [140, 240],
         {"model": {"__rl": True, "mode": "id", "value": MODEL}, "options": {"maxTokensToSample": 4096}}),
    node("memory", "Memory", LC + "memoryBufferWindow", 1.3, [280, 240],
         {"sessionIdType": "customKey", "sessionKey": "={{ $json.body.sessionId }}", "contextWindowLength": 10}),
    node("lookup", "order_lookup", LC + "toolCode", 1.1, [420, 240],
         {"name": "order_lookup",
          "description": "Look up an order. Input: the order code (format TS-0000) and the email used in the order, in one line.",
          "jsCode": read("n8n/order_lookup.js")}),
    node("parser", "Output format", LC + "outputParserStructured", 1.2, [560, 240],
         {"schemaType": "manual", "inputSchema": json.dumps(SCHEMA, indent=2)}),
]


def link(target: str, kind: str) -> dict:
    return {kind: [[{"node": target, "type": kind, "index": 0}]]}


workflow = {
    "name": "client-agent v1",
    "nodes": nodes,
    "connections": {
        "Webhook": link("Raju", "main"),
        "Raju": link("Respond to Webhook", "main"),
        "Claude Sonnet": link("Raju", "ai_languageModel"),
        "Memory": link("Raju", "ai_memory"),
        "order_lookup": link("Raju", "ai_tool"),
        "Output format": link("Raju", "ai_outputParser"),
    },
    "settings": {"executionOrder": "v1", "timezone": "America/Bogota"},
    "active": False,
}

if __name__ == "__main__":
    out = ROOT / "n8n" / "workflow.json"
    out.write_text(json.dumps(workflow, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(nodes)} nodes, system message {len(system_message())} characters")
