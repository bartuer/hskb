# Schema round 1 -- physics (study plan 07 D.3)

Measured 2026-12-01 over every physics record after Phase D: 1977 items (1447 pdf-digital, 285 db, 223 pdf-scan, 22 photo), 47 passages.  Schema: kb/schema/item.schema.json (unversioned = round 0).  Same method as 1-chemtry.md.

## Fill rate per field

| field | in schema | filled | rate |
|---|---|---|---|
| id | yes | 1977 | 100.0 % |
| knowledge | yes | 1977 | 100.0 % |
| time_s | yes | 1977 | 100.0 % |
| answer | yes | 1977 | 100.0 % |
| stem | yes | 1977 | 100.0 % |
| type | yes | 1977 | 100.0 % |
| choices | yes | 270 | 13.7 % |
| solutions | yes | 557 | 28.2 % |
| answer_src | yes | 557 | 28.2 % |
| score | yes | 557 | 28.2 % |
| difficulty | yes | 0 | 0.0 % |
| score_dist | yes | 0 | 0.0 % |
| source | yes | 1977 | 100.0 % |
| source_kind | yes | 1977 | 100.0 % |
| source_rank | yes | 1977 | 100.0 % |
| page | yes | 1692 | 85.6 % |
| figures | yes | 906 | 45.8 % |
| passage | yes | 143 | 7.2 % |
| same_as | yes | 0 | 0.0 % |
| year | yes | 557 | 28.2 % |
| region | yes | 1977 | 100.0 % |
| quality | yes | 0 | 0.0 % |
| tags | yes | 1977 | 100.0 % |
| fidelity | NO | 557 | 28.2 % |
| section | NO | 1977 | 100.0 % |

## Values that do not fit the schema

- `section` and `fidelity` are written by bin/kb_split.py but are not schema properties (accepted only because additional properties are allowed).
- Status squeezed into `tags`: knowledge-pending 1977, vision-split 1692, answer-pending 1420, vision-fixed 10, needs_review 7.  Pipeline states, not content tags.
- Placeholder knowledge id `physics.K.0` on all 1977 items (tagging is Phase E.2).
- `answer` = the string `pending` on 1420 items (every textbook exercise: the 12 e-textbooks print no answers; papers 0 -- every Beijing paper 2016-2025 has its key in the paper or a separate key source): a sentinel in a typed field.
- Paper sub-questions: 155 items are one numbered sub-question of a shared stem (`.q<N>.<sub>`); their `answer` is often a derivation, not a value -- a typed `answer_kind` (value | expression | derivation | drawing) would let E.1 compare final values only.
- GAOKAO-Bench / MM paper names land in `tags` as raw Chinese strings (14 distinct, 285 uses): a paper id, not a tag.
- Figures: 571 vision-crop, 264 db, 246 mineru references -- one field, three origins, no provenance; physics drawings in ANSWERS (a completed graph / force diagram in the key) are referenced from `answer` text, not from `figures`.
- Textbook items: `year` and `score` absent by nature; `time_s` is a flat 180 s suggestion.

## Proposed changes (backward-compatible additions -- NOT applied here)

1-6 as 1-chemtry.md (status object, declared `section`/`fidelity`, db `paper`, figure objects with origin, answer null via status (owner first), schema version), plus:
7. `answer_kind` enum value|expression|derivation|drawing (optional) -- physics open sub-questions mix all four.
8. `units` (string, optional) for value answers, so E.1's numeric re-check compares numbers with units.

Why not applied: one shared schema file and six D.3 rounds run in parallel (06-11); the union is one change for the plan author (same reason as chemtry).
