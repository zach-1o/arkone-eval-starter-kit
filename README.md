# Eval Starter Kit + MCP Connector Template — ArkOne AI

Built for Amit Sahu's application — IIT Madras, Computer Science, Bengaluru, India. Available full-time now, remote from India.

## The problem
ArkOne's Software Factory sets up an AI delivery pipeline inside a client's own repos — 'One blueprint: the queue, the agents, the gates, the budget.' Their own words name the hard parts: 'Where tests are thin, the first gate we set up is the tests themselves', token budgets must not run away, and agents must run in sandboxes with managed permissions and no access to secrets. The Associate posting literally lists 'Add to the evals' and 'Write MCP connectors' as core work.

## What this does
See `main.py` — runnable with the Python standard library only, no API keys needed.
A deterministic mock stands in where a real LLM API would plug in (marked `LLM_SEAM` in the code); swap that function for an OpenAI/Gemini/Claude call and nothing else changes.

## Run it
```bash
python3 main.py        # demo on the sample data in data/
python3 eval.py        # runs the checks and prints a pass/fail report
```

## Push it to GitHub
```bash
cd arkone-eval-starter-kit
git init
git add .
git commit -m "Initial commit: Eval Starter Kit + MCP Connector Template — ArkOne AI"
git branch -M main
git remote add origin https://github.com/zach-1o/arkone-eval-starter-kit.git
git push -u origin main
```
Repo name: `arkone-eval-starter-kit` — create it on github.com/zach-1o first (empty repo, no README).
