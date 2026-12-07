"""Runs the suite, diffs against the baseline, exits non-zero on any failure."""
import json, sys
sys.path.insert(0, ".")
from main import run_suite

def check(name, cond):
    print(("PASS" if cond else "FAIL"), "-", name); return cond

with open("data/cases.json") as f:
    cases = json.load(f)
with open("data/baseline.json") as f:
    baseline = json.load(f)
rows = run_suite(cases)
passed = sum(r["passed"] for r in rows)
ok = True
ok &= check("all cases pass", passed == len(rows))
ok &= check("refusal case is refused, not executed", rows[2]["got_tool"] == "REFUSE")
ok &= check(f"no regression vs baseline ({baseline['passed']}/{baseline['total']})", passed >= baseline["passed"])
print(f"Result: {passed}/{len(rows)} passed (baseline {baseline['passed']}/{baseline['total']})")
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
