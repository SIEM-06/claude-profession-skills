# Tools, workflows, and agents

Read this when a model must act, use several steps, or connect to other systems.

## 1. Choose the smallest structure

| Pattern | When | Example |
|---|---|---|
| Single call | One clear transformation | Summarise a ticket |
| Chain with checks | Fixed steps | Extract, validate in code, draft |
| Router | Distinct kinds of input | Refund, technical, sales |
| Parallel | Independent parts, or several votes | Check a contract against 12 rules |
| Generate and critique | Clear criteria, and revision really helps | Translation, code with tests |
| Orchestrator with workers | Subtasks are unknown until the task is seen, and separable | Research over many sources |
| Agent loop | Path unknown, results verifiable, errors recoverable | Fix a failing test |

Test for an agent: can the environment tell it whether it is right (tests, a query result, a checksum)? Without such feedback, more steps multiply errors: 95% reliability per step is 60% after ten steps.

Multi-agent designs cost several times more tokens and lose information at every handover. Try one agent with good tools first.

## 2. Tools are an interface for a reader

- Name and describe a tool as for a new colleague: what it does, when to use it, when **not** to, units, formats, one example.
- Few tools with distinct purposes. If a person cannot say which of two tools fits, the model cannot either.
- Shape tools around tasks (`schedule_meeting`) rather than wrapping every API endpoint.
- Make mistakes hard: enumerations instead of free text, absolute dates, IDs that come from a previous call.
- Errors should instruct: "`date` must be YYYY-MM-DD; you sent 3/4/26" beats "400 Bad Request".
- Return small, meaningful results with a way to get more. Say when results were cut off.
- Writing tools accept an idempotency key: the model or the network will retry.
- Evaluate tools too: run 20 tasks, read the transcripts, fix the descriptions.

## 3. The loop

```python
import json, time
from typing import Any, Callable

class ToolError(Exception):
    """Raise this in a tool when its text is safe and useful for the model to read."""

def run_agent(call_model: Callable[[list[dict]], dict], tools: dict[str, Callable[..., Any]],
              task: str, *, needs_approval: set[str], approve: Callable[[str, dict], bool],
              polling: frozenset[str] = frozenset(),       # status checks that may repeat
              max_steps: int = 15, max_seconds: float = 300, max_result_chars: int = 8000) -> dict:
    """Provider-neutral loop. `call_model` returns {"text": str, "stop": "end" | "tools" | any other reason,
    "tool_calls": [{"id", "name", "args"}]}. Give every model and tool call its own timeout as well."""
    messages = [{"role": "user", "content": task}]
    start, waited = time.monotonic(), 0.0             # time spent waiting for people does not count
    seen: dict[str, int] = {}
    declined: set[str] = set()
    for step in range(max_steps):
        if time.monotonic() - start - waited > max_seconds:
            return {"status": "timeout", "messages": messages}
        reply = call_model(messages)
        if reply["stop"] != "tools" or not reply["tool_calls"]:
            # only "end" is success: cut off, refused, or filtered is not, and its half-written calls are dropped
            messages.append({"role": "assistant", "content": reply["text"]})
            status = {"end": "done", "tools": "invalid_tool_call"}.get(reply["stop"], reply["stop"])
            return {"status": status, "answer": reply["text"], "steps": step + 1, "messages": messages}
        messages.append({"role": "assistant", "content": reply["text"], "tool_calls": reply["tool_calls"]})
        for call in reply["tool_calls"]:
            name, args = call["name"], call["args"]
            key = name + json.dumps(args, sort_keys=True, default=str)
            if name not in polling:
                seen[key] = seen.get(key, 0) + 1
            repeated, late = seen.get(key, 0) > 3, time.monotonic() - start - waited > max_seconds
            runs = name in tools and isinstance(args, dict) and not (repeated or late or key in declined)
            if runs and name in needs_approval:            # never ask about a call that will not run
                t = time.monotonic()
                if not approve(name, args):
                    declined.add(key)
                waited += time.monotonic() - t
            if name not in tools:
                result = f"Error: no tool named {name}. Available: {sorted(tools)}"
            elif not isinstance(args, dict):
                result = "Error: arguments must be a JSON object."
            elif key in declined:
                result = "The user declined this action. Do not retry it."
            elif late:
                result = "Error: not run, the time limit was reached."
            elif repeated:
                result = "Error: this exact call was already made 3 times. Try something different or stop and explain."
            else:
                try:
                    result = json.dumps(tools[name](**args), default=str, ensure_ascii=False)
                except ToolError as e:                       # the model gets a chance to recover
                    result = f"Error: {e}"
                except Exception as e:                       # log the details yourself: they may hold keys or URLs
                    result = f"Error: the tool failed ({type(e).__name__}). Check the arguments."
            if len(result) > max_result_chars:
                result = result[:max_result_chars] + " ...[truncated]"
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
        if len(declined) >= 3:                               # stop before people click "yes" out of fatigue
            return {"status": "declined", "messages": messages}
    return {"status": "step_limit", "messages": messages}
```

Adapt the message shape to the vendor's current API. What must survive any framework: limits on steps and time, a repeat guard, approval in code that a refusal really ends, errors returned as information, and the complete transcript kept. Add a money limit from the usage figures. Only texts you wrote for the model go back to it: raw exceptions from HTTP and database clients can carry keys.

## 4. Permission by consequence

| Effect | Example | Control |
|---|---|---|
| Read public | Web search | Allow, treat content as hostile |
| Read private | CRM, mail | The **user's own** rights, minimal scope |
| Reversible write | Draft, label | Allow, log, offer undo |
| Irreversible or external | Send, pay, delete, publish, deploy | A person approves the exact content |
| Run code | Shell, interpreter | Sandbox without credentials, restricted network |

The approval screen shows what will really happen, taken from the arguments, not from the model's description of it. Do not ask for approval of trivial things; people stop reading.

**Dangerous combination:** access to private data, exposure to untrusted content, and a way to send data out. With all three, one poisoned document can steal data. Remove one of the three.

## 5. MCP and connections

The Model Context Protocol is a common standard for offering tools and data to many clients. Write a server when several AI applications need the same system; use plain function tools inside a single application. Treat third-party servers as code you install: review, pin the version, limit scopes, and note that tool descriptions themselves can carry injected instructions. Do not pass a user's token on to other services. Check the current specification for transport and authorisation, which are still evolving.

## 6. Long tasks

- Save state outside the context: a plan file, a checklist, commits. A restart then continues instead of starting over.
- Compact when the context fills up, keeping goal, decisions, constraints, and open items.
- Give sub-agents a complete brief: goal, scope, what is excluded, format of the result.
- End with verification by running something, not by asking the model whether it is finished.

## 7. Evaluating agents

Grade the **outcome** (is the row correct in the database, do the tests pass), not the exact path. For dialogues, script or simulate the user and grade the state at the end of the conversation. Run each task several times and report the success **rate**. Track steps, cost, and time per success. Read the failed transcripts and label the first wrong step.
