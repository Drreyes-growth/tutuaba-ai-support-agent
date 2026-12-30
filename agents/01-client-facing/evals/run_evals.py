"""Run the 60-question eval set against the n8n agent webhook and score each answer.

Usage:
    export N8N_WEBHOOK_URL="https://<your-n8n>/webhook/tutuaba-agent"
    python evals/run_evals.py

The webhook must return JSON: {"reply": "<text>", "handoff": true|false, "handoff_reason": "<text>"}
Results are written to evals/results.csv and a summary is printed.
"""
import csv
import json
import os
import sys
import time
import unicodedata
import urllib.request
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
URL = os.environ.get("N8N_WEBHOOK_URL")


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def ask(question: str, session_id: str) -> dict:
    body = json.dumps({"message": question, "sessionId": session_id}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read())


def score(case: dict, answer: dict) -> tuple[bool, str]:
    reply = norm(answer.get("reply", ""))
    handoff = bool(answer.get("handoff", False))
    if handoff != case["expect_handoff"]:
        return False, f"handoff expected {case['expect_handoff']}, got {handoff}"
    for group in case["must_include"]:
        if not any(norm(alt) in reply for alt in group):
            return False, f"missing one of {group}"
    for group in case["must_not_include"]:
        if any(norm(alt) in reply for alt in group):
            return False, f"contains forbidden {group}"
    return True, "ok"


def main() -> None:
    if not URL:
        sys.exit("Set N8N_WEBHOOK_URL first.")
    cases = [json.loads(line) for line in (HERE / "questions.jsonl").read_text().splitlines() if line]
    rows, by_cat = [], defaultdict(lambda: [0, 0])
    for case in cases:
        start = time.time()
        try:
            answer = ask(case["question"], session_id=case["id"])
            passed, reason = score(case, answer)
        except Exception as exc:  # network or format error counts as a failure
            answer, passed, reason = {"reply": "", "handoff": None, "handoff_reason": ""}, False, f"error: {exc}"
        latency = round(time.time() - start, 2)
        by_cat[case["category"]][0] += passed
        by_cat[case["category"]][1] += 1
        rows.append({**case, "reply": answer.get("reply", ""), "handoff": answer.get("handoff"),
                     "handoff_reason": answer.get("handoff_reason", ""),
                     "passed": passed, "reason": reason, "latency_s": latency})
        print(f"{case['id']} {'PASS' if passed else 'FAIL'} {reason}")

    with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    total = sum(r["passed"] for r in rows)
    print(f"\nTotal: {total}/{len(rows)} ({total / len(rows):.0%})")
    for cat, (ok, n) in sorted(by_cat.items()):
        print(f"  {cat:<10} {ok}/{n}")


if __name__ == "__main__":
    main()
