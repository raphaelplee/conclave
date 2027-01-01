---
name: judicator
description: The judicator sets one judge over each guardrail the work demands
argument-hint: work="<intent | command | description>"
disable-model-invocation: true
---

# judicator
1. Choose. Complete steps 1–3 of the [templar](../templar/SKILL.md)
2. Split. The [TE](TE), the ideology and the top-level standards (standards outside any domain folder) are shared and always kept: they bind every call. Every other chosen guardrail gets its own fresh subagent, its judge. Add a column to the table: shared or judge
3. Demand. Start all the judges in parallel. Start each prompt with the full text of this skill, of the shared guardrails and of the judge's one guardrail, as templar step 4 defines it. Each judge returns what its guardrail demands of the work, citing the rule behind each demand. A judge rules on its own guardrail only, and never does the work
4. Work. Always delegate the work to a fresh subagent, the worker. Start its prompt with the full text of this skill, of the shared guardrails and of every demand, as templar step 4 defines it. If the worker delegates any part of its work, it must run this skill from step 1 for that subtask
5. Judge. Send the result to the same judges in parallel. Each returns pass, or every violation with its rule
6. Settle. Return the violations to the worker to fix, then repeat step 5 until every judge passes. Where two judges conflict, the shared guardrails decide; where they do not, stop and ask the user. Give each judge's verdict in the final reply
