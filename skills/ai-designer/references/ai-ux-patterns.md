# AI Experience Design: Patterns and Templates

Reference for Mode A. Use the parts the project needs; do not dump the whole file into an answer.

## 1. Choosing the interaction model

| Model | Use when | Avoid when |
|---|---|---|
| **No AI (plain control)** | The task is deterministic and a button, filter, or form does it | Users truly need open-ended input |
| **Inline suggestion** (autocomplete, smart defaults) | The user is already working in a field or editor and accepts or ignores with one key | The suggestion needs explanation to be trusted |
| **One-click action** ("Summarize", "Rewrite shorter") | The intent is common and predictable | Users need to steer the result in many ways |
| **Side-panel copilot** | The user works on an object (document, record, design) and needs help with it in context | There is no object to anchor to |
| **Chat** | The task is exploratory, multi-turn, and hard to predict | The same three requests make up most usage (make them buttons) |
| **Background agent** | The task is long, multi-step, and the user wants the outcome, not the process | Actions are irreversible and cannot be reviewed first |

Rule of thumb: choose the option that asks the least from the user while leaving them in control. Combine models when useful, for example one-click actions that open a chat for refinement.

## 2. State table template

Fill one table per AI surface. Every row needs real copy.

| State | Trigger | What the user sees | Copy | Available actions |
|---|---|---|---|---|
| Idle / empty | First visit, nothing asked yet | Capability line, 3 to 4 starter prompts | "Ask about your orders, returns, or delivery times." | Pick a starter, type |
| Input | User typing | Input field, send button, attachment rules | Placeholder scoped to the job | Send, attach, cancel |
| Processing | Request sent | Progress within 1 second; streaming text or step list | "Checking your order history…" | Stop |
| Partial result | Streaming, or agent mid-task | Content arriving, clearly unfinished | Step labels | Stop, keep reading |
| Result | Complete | Answer, sources, AI label | n/a | Copy, edit, retry, feedback, act |
| Low confidence | Weak retrieval, ambiguous request | Answer with a plain-language caveat, or a clarifying question | "I found two orders that match. Which one do you mean?" | Choose, rephrase |
| Error (system) | Timeout, service down | What failed, in plain words; input preserved | "That took too long and I stopped. Your message is saved." | Retry, non-AI path |
| Refusal | Out of scope or unsafe | What it cannot do and what it can | "I can't give medical advice. I can help you find a clinic." | Alternative, human handoff |
| Interrupted | User stopped or left | Partial output kept and marked | "Stopped. Here is what I had so far." | Resume, discard |
| Limit reached | Quota, context length | The limit and the next step | "This conversation is getting long. Start a new one to keep answers accurate." | New chat, summary |

## 3. Latency

- Up to about 0.1 s feels instant; no indicator needed.
- Up to about 1 s keeps the user's flow; show a subtle indicator.
- Past about 10 s attention is lost; show named progress steps, allow the user to leave and be notified, and always offer Stop.
- Stream text when the answer is long. Do not stream when the output is only useful once complete (a structured form fill, a number); show a skeleton instead.
- For screen readers, announce start and completion in a polite live region. Do not announce every token.

## 4. Autonomy ladder

Match the level to the cost of a mistake.

| Level | Behavior | Fits | Required controls |
|---|---|---|---|
| 1. Suggest | Shows an option; user does the action | High-stakes or new features | Dismiss |
| 2. Draft | Prepares the full result; user approves before it takes effect | Messages, edits, purchases | Edit, approve, reject |
| 3. Act with undo | Does it immediately; easy reversal | Low-risk, reversible actions | Visible undo, activity log |
| 4. Act and report | Works in the background, reports after | Routine tasks with proven reliability | Activity log, pause, scope settings |

Rules:
- Irreversible, costly, or outward-facing actions (send, pay, delete, publish) stay at level 2 or lower unless the user has explicitly opted in.
- For agents, show the plan before execution, show progress during, and give a summary with a diff after.
- Let users raise autonomy gradually as the system earns it. Never raise it silently.

## 5. Trust calibration

- **Sources:** cite at the claim level where facts matter; make citations open the exact passage.
- **AI labelling:** mark generated content, and keep the mark when content is copied into a shared space.
- **Uncertainty:** express it in words tied to a cause ("I couldn't find a policy document for 2026, so this is based on 2025"). Avoid numeric confidence unless it is calibrated.
- **Verification:** put the check one click away (view source, compare with original, show changes).
- **Overtrust signals to avoid:** authoritative tone on weak evidence, hiding that content is generated, human personas that imply judgment.

## 6. Failure and recovery checklist

For each of these, the spec states what the user sees and what they can do next:

- The answer is wrong and the user notices. (Edit, retry with guidance, report.)
- The answer is wrong and the user does not notice. (Mitigate with sources, review steps, and limits on autonomy.)
- The system misunderstood the request. (Clarifying question, show interpreted intent.)
- The system is slow or unavailable. (Preserve input, non-AI fallback.)
- The system refuses. (Explain scope, offer an alternative.)
- The user wants a human. (Handoff with context carried over, so they do not repeat themselves.)

## 7. Conversation design

Define before writing dialogue:

- **Role:** what the assistant is for, in one sentence.
- **Voice:** three adjectives with a "this, not that" example for each (for example "direct, not curt").
- **Boundaries:** topics it declines, and how it declines.
- **Turn rules:** one question at a time; confirm before acting; lead with the answer; keep the first reply short with an offer to expand.

Sample dialogue set to deliver:

1. Happy path.
2. Ambiguous request (clarification).
3. Out-of-scope request (refusal with redirection).
4. Error mid-task (recovery).
5. Frustrated user (de-escalation and human handoff).

## 8. Metrics

| Question | Metric |
|---|---|
| Do users get the job done? | Task completion rate |
| Is the output good enough to use? | Acceptance rate, edit distance after acceptance |
| Does it understand them? | Retry and rephrase rate |
| Is it fast enough? | Time to first token, time to useful result |
| Do they trust it appropriately? | Source-open rate, override rate, reported errors |
| Does it fail gracefully? | Fallback and human-escalation rate, abandonment after error |

Pair numbers with qualitative review of real transcripts; metrics alone hide why something fails.

## 9. Spec outline for handoff

1. Problem and target user
2. Interaction model and why (with rejected alternatives)
3. User flow (numbered steps or diagram)
4. State table
5. Autonomy level and confirmation rules
6. Conversation design and sample dialogues
7. Microcopy for all states
8. Accessibility notes
9. Data and privacy notes (what is sent, stored, shown)
10. Metrics and test plan
11. Open questions and risks
