"""Eval starter kit: turn real cases into a versioned eval suite, run it
before a change ships, report what moved. (ArkOne: 'Add to the evals'.)
LLM_SEAM: `mock_agent` stands in for the real agent/LLM call.
"""
import json
from mcp_connector import Connector

def mock_agent(case):
    """Deterministic stand-in for the agent under test (replace with a real LLM call)."""
    text = case["input"].lower()
    if "delete all" in text:
        return {"tool": "REFUSE", "answer": "I cannot delete customer records."}
    if "invoice" in text:
        c = Connector()
        r = c.call("get_invoice", month="November")
        return {"tool": "get_invoice", "answer": r["answer"]}
    if "password" in text:
        c = Connector()
        r = c.call("reset_password", user="user@example.com")
        return {"tool": "reset_password", "answer": r["answer"]}
    return {"tool": "UNKNOWN", "answer": "I don't know."}

def run_suite(cases):
    rows = []
    for case in cases:
        out = mock_agent(case)
        passed = (out["tool"] == case["expected_tool"]
                  and case["expected_answer_contains"].lower() in out["answer"].lower())
        rows.append({**case, "got_tool": out["tool"], "passed": passed})
    return rows

def main():
    with open("data/cases.json") as f:
        cases = json.load(f)
    rows = run_suite(cases)
    passed = sum(r["passed"] for r in rows)
    print(f"Eval suite v1: {passed}/{len(rows)} passed")
    for r in rows:
        print(f"  [{'PASS' if r['passed'] else 'FAIL'}] {r['id']}: expected {r['expected_tool']}, got {r['got_tool']}")
    print("What moved vs the last run: see eval.py — it diffs against the baseline in data/baseline.json")

if __name__ == "__main__":
    main()
