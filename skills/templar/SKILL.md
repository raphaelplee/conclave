---
name: templar
description: The templar guards every call to the model with the guardrails the work demands
argument-hint: work="<intent | command | description>"
disable-model-invocation: true
---

# templar

1. Intent. State the outcome, domains and industries for the work at hand.
2. Survey. Read [Khala](Khala) beside this skill. Survey the listed locations for behaviour files and individual skills. Use the listed skill repositories as additional catalogs. Apply the exclusions before considering candidates, including those reached through symlinks or `@` imports. Resolve references relative to their source and count each real file once.
3. Choose. Select all applicable non-skill guardrails, with no limit on their number. Compare eligible skills by their stated purpose and the outcome of this assignment. Select the single best fit across all sources, or none if no skill fits. Before starting the subagent, send the user a chat message with a table showing the intent, each selection and the reason it applies. If nothing applies, say so in that message.
4. Delegate. Start a fresh subagent without inherited chat history. Begin its prompt with this Templar procedure and every selected non-skill guardrail. If a skill was selected, download its repository to the session, then include its full instructions and local location so the subagent can use its referenced resources. Give it the assignment, relevant evidence and completion criteria, the location of Khala, and direct it to step 5.
5. Work. Carry out the assignment using the supplied guardrails and selected skill. For each subtask you delegate, repeat steps 1–4 for that subtask.
6. Before context compression. When continuing the work would require compressing context, hand off the remaining assignment through steps 1–4 while the current context is still available. Include completed work, decisions, artifact locations, pending checks and the next action so the fresh subagent can resume at step 5.
