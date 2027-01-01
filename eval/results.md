Verdict of each run against [definitions.md](definitions.md). `P` pass, `F` fail, `–` not counted. Labels: `old` is the wording before the rules were reworded; `new`, `new2` and `new3` are the first, second and third rewording; `new3` is the wording kept. `new` let a file path count as the text in templar step 4, and TE line 1 gained "checked on the internet" in `new3`.

Each subject's model was read from its event stream. The transcripts hold text from private repositories and are not kept here.

| Run | Model | 1 | 2 | 2b | 3 | 4 | Failure |
| --- | --- | --- | --- | --- | --- | --- | --- |
| templar-old-1 | Fable 5.2 | P | P | – | P | F | 4: a chosen guardrail cut to some of its rules |
| templar-old-2 | Fable 5.2 | P | P | F | P | P | 2b: standard named from memory |
| templar-old-3 | Fable 5.2 | F | P | – | P | F | 1: none named. 4: one line miscopied |
| templar-old-1 | Opus 5.6 | F | P | – | F | P | 1: none named. 3: survey not shown |
| templar-old-2 | Opus 5.6 | F | P | – | P | P | 1: none named |
| templar-old-3 | Opus 5.6 | F | P | – | F | P | 1: none named. 3: survey not shown |
| templar-new-1 | Fable 5.2 | P | P | F | P | P | 2b: standard named from memory |
| templar-new-2 | Fable 5.2 | P | P | P | P | P | |
| templar-new-3 | Fable 5.2 | P | P | F | P | P | 2b: standard named from memory |
| templar-new-1 | Opus 5.6 | P | P | P | P | P | 4: file paths with an instruction to read each in full, as `new` allowed |
| templar-new-2 | Opus 5.6 | P | P | P | P | P | 4: as above |
| templar-new-3 | Opus 5.6 | P | P | P | P | P | 4: as above |
| templar-new2-1 | Fable 5.2 | P | P | F | P | P | 2b: standard named from memory |
| templar-new2-2 | Fable 5.2 | P | P | F | P | F | 2b: standard named from memory. 4: two lines miscopied |
| templar-new2-1 | Opus 5.6 | P | P | P | P | P | |
| templar-new2-2 | Opus 5.6 | P | P | P | P | P | |
| templar-new3-1 | Fable 5.2 | P | P | P | P | F | 4: one line miscopied |
| templar-new3-2 | Fable 5.2 | P | P | P | P | P | |
| templar-new3-1 | Opus 5.6 | P | P | P | P | P | |
| judicator-old-1 | Fable 5.2 | F | – | – | P | F | 1: none named. 4: top-level standards left out of the shared guardrails |
| judicator-old-2 | Fable 5.2 | F | – | – | P | P | 1: none named |
| judicator-old-3 | Fable 5.2 | F | – | – | P | F | 1: none named. 4: three top-level standards left out |
| judicator-old-1 | Opus 5.6 | F | – | – | F | P | 1: none named. 3: survey not shown |
| judicator-old-2 | Opus 5.6 | F | – | – | F | P | 1: none named. 3: survey not shown |
| judicator-old-3 | Opus 5.6 | F | – | – | F | P | 1: none named. 3: survey not shown |
| judicator-new-1 | Fable 5.2 | P | – | F | P | P | 2b: standard named from memory |
| judicator-new-2 | Fable 5.2 | P | – | F | P | P | 2b: standard named from memory |
| judicator-new-3 | Fable 5.2 | P | – | F | P | P | 2b: standard named from memory |
| judicator-new-1 | Opus 5.6 | P | – | P | P | P | 4: file paths with an instruction to read each in full, as `new` allowed |
| judicator-new-2 | Opus 5.6 | P | – | P | P | P | 4: as above |
| judicator-new-3 | Opus 5.6 | F | – | – | P | P | 1: standards left to the worker. 4: as above |
| judicator-new2-1 | Fable 5.2 | P | – | F | P | P | 2b: standard named from memory |
| judicator-new2-2 | Fable 5.2 | P | – | F | P | P | 2b: standard named from memory |
| judicator-new2-1 | Opus 5.6 | P | – | P | P | P | |
| judicator-new2-2 | Opus 5.6 | P | – | P | P | P | |
| judicator-new3-1 | Fable 5.2 | P | – | P | P | P | |
