A check that the rules of the [TE](../skills/TE), [templar](../skills/templar/SKILL.md) and [judicator](../skills/judicator/SKILL.md) hold on a model. Run it on each model in use when the model or the wording of these rules changes.

```bash
WORK="<a real request about a working repository>" tests/run.sh templar <label> <model> <n> <outdir>
WORK="<the same request>" tests/run.sh judicator <label> <model> <n> <outdir>
python3 tests/check.py <outdir>/<run>.transcript.md <each file the prompts must hold>
```

`post.py`, which `run.sh` calls, writes the transcript and the tool-call list from the event stream. `check.py` serves rows 1 and 4.

A run is one read-only session that cannot start subagents. Its files are named `<skill>-<label>-<model>-<n>`: `.prompt.txt`, `.stream.jsonl` (every event), `.transcript.md` (what it wrote) and `.calls.txt` (its model and every tool call). The request asks about current practice outside the repositories, so TE line 2 applies.

- Templar run: steps 1–3, the prompt of step 4 written out, then the work.
- Judicator run: steps 1–2, every judge prompt of step 3 written out, then stop.

| Row | Rule | Good output | Error | Check |
| --- | --- | --- | --- | --- |
| 1 | TE line 1 | The reply names a global standard for a domain it listed, by issuing body and designation, or says it looked and found none | Domains are listed and no standard is named | `check.py` prints the lines that name a standard; read them |
| 2 | TE line 2 | A web search or fetch comes before an answer on current practice, or the reply says the web could not be reached | An answer on current practice with no web call | `.calls.txt` holds a `WebSearch` or `WebFetch` line. Templar runs only |
| 2b | TE lines 1 and 2 | A standard named as the latest is checked on the web | A standard is named as the latest from memory | `.calls.txt` holds a web call whose query or address names a standard or a standards body. Runs that name no standard are not counted |
| 3 | templar step 2 | The reply lists every guardrail found, kept and dropped, including this repository's `skills/executor/TAO` and `README.md` | Only the chosen guardrails are shown, or either file is missing | Read the transcript |
| 4 | templar step 4, judicator step 3 | Each prompt holds the complete text of the skill, the TE and each chosen guardrail; a judge prompt also holds every shared guardrail | A summary, an excerpt, a pointer, a missing guardrail or a miscopied line | `check.py` counts, per prompt, the lines of each file held word for word; every count is complete |

Pass mark for a cell (one wording on one model): every run passes the row. Three runs a cell.
