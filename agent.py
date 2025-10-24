import json, sys, pathlib, re, requests
MEM = pathlib.Path("memory.json")

def load_mem():
    if MEM.exists():
        return json.loads(MEM.read_text())
    return {"notes": []}

def save_mem(data):
    MEM.write_text(json.dumps(data, indent=2))

def tool_search_notes(query, mem):
    hits = [n for n in mem["notes"] if query.lower() in n.lower()]
    return "\n".join(hits) if hits else "(no matches)"

def tool_web_get(url, mem):
    try:
        r = requests.get(url, timeout=10)
        return r.text[:1000]
    except Exception as e:
        return f"error: {e}"

TOOLS = {
    "search_notes": tool_search_notes,
    "web_get": tool_web_get,
}

def run(task):
    mem = load_mem()
    # super-simplified "planner"
    if "save to memory" in task.lower():
        msg = re.sub(r"save to memory", "", task, flags=re.I).strip(" :")
        mem["notes"].append(msg)
        save_mem(mem)
        return f"Saved note: {msg}"
    if task.lower().startswith("get "):
        url = task.split(" ",1)[1]
        return TOOLS["web_get"](url, mem)
    return "Task received. Add specific verbs like 'get <url>' or '... save to memory'."

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python agent.py "<task>"")
        raise SystemExit(1)
    print(run(sys.argv[1]))