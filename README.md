# ai-agent-starter

A minimal Python scaffold for building a tool-using agent without heavy frameworks.

## Features
- Simple function tools (`search_notes`, `web_get`) wired via a registry
- Memory stub (JSON file)
- Deterministic planning loop

> This is framework-agnostic so you can swap the LLM later.

## Run
```bash
python agent.py "Find three quotes about perseverance and save to memory"
```