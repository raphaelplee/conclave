---
name: templar
description: The templar guards every call to the model with the guardrails the work demands
argument-hint: work="<intent | command | description>"
disable-model-invocation: true
---

# templar
1. Intent. State the intent of the work, and the domains and industries involved
2. Survey. List in the reply the guardrails available in the working repositories, the user's agent config (`~/.claude`, `~/.codex`, `~/.gemini`, `~/.agents`) and this repository. See [khala](khala) for guardrail examples. Resolve symlinks and `@` imports. One entry per real file
3. Choose. Keep the guardrails suitable to the intent, drop the rest. Before step 4, write the mapping to the user as a markdown table in the reply, not only in thinking or the subagent prompt: intent, guardrail, reason. Repeat the table in the final reply
4. Delegate. Always delegate the work to a fresh subagent. Start its prompt with the full text of this skill, of the [TE](TE) and of each guardrail selected in steps 1–3, unabridged. A file path does not count as the text; if the text cannot be sent, stop and tell the user. Direct it to step 5
5. Further delegation. If the subagent delegates any part of its work, it must first complete steps 1–3 for that subtask, then use step 4 to hand it off. Otherwise, proceed to step 6.
6. Work. Do the work, bound by the [TE](TE) and the guardrails. If continuing would require context compression, use steps 1–4 to hand the remaining work to a fresh subagent before compression. Include completed work, decisions, artifact locations, pending checks, and the next action in its prompt.
