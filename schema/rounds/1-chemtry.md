# Schema round 1 -- chemtry (study plan 08 D.3)

Measured 2026-12-01 over every chemtry record after Phase D: 1690 items (919 pdf-digital, 544 pdf-scan, 30 photo, 197 db), 46 passages. Schema: kb/schema/item.schema.json (unversioned = round 0).

## Fill rate per field

| field | in schema | filled | rate |
|---|---|---|---|
| id | yes | 1690 | 100.0 % |
| knowledge | yes | 1690 | 100.0 % |
| time_s | yes | 1690 | 100.0 % |
| answer | yes | 1690 | 100.0 % |
| stem | yes | 1690 | 100.0 % |
| type | yes | 1690 | 100.0 % |
| choices | yes | 554 | 32.8 % |
| solutions | yes | 465 | 27.5 % |
| answer_src | yes | 465 | 27.5 % |
| score | yes | 509 | 30.1 % |
| difficulty | yes | 0 | 0.0 % |
| score_dist | yes | 0 | 0.0 % |
| source | yes | 1690 | 100.0 % |
| source_kind | yes | 1690 | 100.0 % |
| source_rank | yes | 1690 | 100.0 % |
| page | yes | 1492 | 88.3 % |
| figures | yes | 436 | 25.8 % |
| passage | yes | 200 | 11.8 % |
| same_as | yes | 0 | 0.0 % |
| year | yes | 509 | 30.1 % |
| region | yes | 1690 | 100.0 % |
| quality | yes | 0 | 0.0 % |
| tags | yes | 1690 | 100.0 % |
| fidelity | NO | 509 | 30.1 % |
| section | NO | 1690 | 100.0 % |

## Values that do not fit the schema

- `section` (1690/1690) and `fidelity` (509/1690) are written by bin/kb_split.py but are not schema properties (accepted only because the schema allows additional properties).
- Status squeezed into `tags`: knowledge-pending 1690, answer-pending 1225, vision-split 1493, vision-fixed 6, needs_review 3.  They are pipeline states, not content tags.
- Placeholder knowledge id `chemtry.K.0` on all 1690 items (tagging is Phase E.2); it passes the id pattern but is not a real point.
- `answer` = the string `pending` on 1225 items (2025 has no key; 2019's key covers 9 chemistry questions under its own numbering; textbook exercises print no answers): a sentinel in a typed field.
- GAOKAO-Bench paper names land in `tags` as raw Chinese strings (14 distinct, 197 uses, case variants such as two forms of 'New Curriculum I'): it is a paper id, not a tag.
- Figures: paper items reference MinerU crops (`ocr/<src>/.../images/<sha>.jpg`), textbook items vision-box crops (`ocr/<src>/figures/<ch>.<sec>.<n>-fK.png`), GAOKAO-MM items the db pictures (`raw/gkmm-chemtry/img/...`): one field, three origins, no provenance.
- Textbook items: `year` and `score` are absent by nature; `time_s` is a flat 180 s suggestion, not paper-derived.

## Proposed changes (all backward-compatible additions -- NOT applied here)

1. `status`: {knowledge: pending|tagged, answer: pending|official|book|cross-verified|needs_review, split: ocr|vision|vision-fixed} -- moves pipeline state out of `tags`.
2. `section` (string) and `fidelity` (number 0..1) as declared optional properties.
3. `paper` (string, e.g. 'national-1') for the source paper name of db items; normalise the GAOKAO-Bench category strings.
4. `figures[]` items may be objects {path, origin: mineru|vision-crop|db, page, box} (a plain string stays valid).
5. `answer` may be null instead of the `pending` sentinel (needs `required` relaxed or a status field: breaking for readers that assume a string -> owner first).
6. Schema `version` field (`$comment` or `x-version`) so a round can bump it.

Why not applied: plan 08 D.3 applies backward-compatible additions with a version bump and a re-check of every subject; the same round runs for 5 other subjects in parallel (06, 07, 09, 10, 11 D.3), and one schema file is shared.  Applying chemtry's proposal alone would race them; the union of the six round files is one schema change (author / orch decision).
