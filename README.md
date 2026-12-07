# Feet-to-Meters Agent (Python)

A lightweight, deterministic **agent-style** application. It interprets natural-language requests, routes to a conversion tool, and returns an explanation. No LLM, API key, or third-party packages are required.

## Files
- `main.py`: CLI and interactive loop
- `agent.py`: intent parsing and tool orchestration
- `converter.py`: exact Decimal conversion
- `test_agent.py`: unit tests

## Run
```bash
python main.py "convert 10 feet to meters"
python main.py
python -m unittest discover -v
```

Example: `10 feet = 3.048 meters (1 foot = 0.3048 meters).`

This is a rule-based agentic pattern, not an autonomous LLM agent. For an LLM-powered version, add a model-based planner with a restricted conversion tool.
