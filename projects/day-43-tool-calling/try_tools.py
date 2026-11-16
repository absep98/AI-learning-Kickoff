import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "day-27" / "awesome-project"))
from assistant import groq_client
import json
import groq
from datetime import datetime
MODEL = "qwen/qwen3.8-27b"
days_dir = Path(__file__).parent.parent.parent / "days"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_day_note",
            "description": "Read the learning note for one specific day number.",
            "parameters": {
                "type": "object",
                "properties": {
                    "day": {"type": "integer", "description": "The day number, e.g. 42"}
                },
                "required": ["day"]
            }
        }
    }, {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "Get the current time.",
            "parameters": {"type": "object", "properties": {}}
        }
    }
]

def read_day_note(day):
    days = list(days_dir.glob(f"day-{day:02d}-*.md"))
    if not days:
        return "No note for that day"
    return days[0].read_text(encoding="utf-8")

def run_tool(name, args):
    if name == "read_day_note":
        if not isinstance(args.get("day"), int):
            return "error: day must be an integer"
        return read_day_note(args["day"])

    if name == "get_time":
        return datetime.now().strftime("%Y-%m-%d %H:%M")

    return "error: unknown tool"


question = "what did i learn on day 42, and what time is it?"
messages = [{"role": "user", "content": question}]

for step in range(5):
    try:
        result = groq_client.chat.completions.create(
                model = MODEL,
                temperature = 0,
                messages = messages,
                tools = TOOLS,
            )
    except groq.BadRequestError as err:
        print('model error, retrying:', err.code)
        continue

    msg = result.choices[0].message
    
    if not msg.tool_calls:
        print(msg.content)
        break
    messages.append(msg)
    for c in msg.tool_calls:
        try:
            args = json.loads(c.function.arguments)
        except json.JSONDecodeError as err:
            args = {}
            print("caught:", err) 
        out = run_tool(c.function.name, args)
        messages.append({"role": "tool", "tool_call_id": c.id, "content": out})
        args = {}
else:
    print("gave up after 5 steps")

print(run_tool("read_day_note", {"day": "forty-two"}))
print(run_tool("read_day_note", {"day": 42})[:100])
print(run_tool("hack", {}))
