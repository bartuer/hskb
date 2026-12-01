# Schema round 1 -- biology (study plan 09 D.3)

Measured 2026-12-01 over every biology record after Phase E: 1602 items (1195 pdf-digital, 309 db, 82 pdf-scan, 16 photo), 140 passages.  Schema: kb/schema/item.schema.json (unversioned = round 0).  Same method as 1-chemtry.md / 1-physics.md.

## Fill rate per field

| field | in schema | filled | rate |
|---|---|---|---|
| id | yes | 1602 | 100.0 % |
| knowledge | yes | 1602 | 100.0 % |
| time_s | yes | 1602 | 100.0 % |
| answer | yes | 1602 | 100.0 % |
| stem | yes | 1602 | 100.0 % |
| type | yes | 1602 | 100.0 % |
| choices | yes | 336 | 21.0 % |
| solutions | yes | 1602 | 100.0 % |
| answer_src | yes | 1602 | 100.0 % |
| score | yes | 525 | 32.8 % |
| difficulty | yes | 0 | 0.0 % |
| score_dist | yes | 0 | 0.0 % |
| source | yes | 1602 | 100.0 % |
| source_kind | yes | 1602 | 100.0 % |
| source_rank | yes | 1602 | 100.0 % |
| page | yes | 1293 | 80.7 % |
| figures | yes | 211 | 13.2 % |
| passage | yes | 417 | 26.0 % |
| same_as | yes | 1 | 0.1 % |
| year | yes | 618 | 38.6 % |
| region | yes | 1602 | 100.0 % |
| quality | yes | 1602 | 100.0 % |
| tags | yes | 797 | 49.8 % |
| fidelity | NO | 1602 | 100.0 % |
| ocr_review | NO | 146 | 9.1 % |
| review | NO | 50 | 3.1 % |
| section | NO | 618 | 38.6 % |
| tag_check | NO | 30 | 1.9 % |
| tagged_by | NO | 1602 | 100.0 % |
| verify | NO | 1602 | 100.0 % |

## Values that do not fit the schema

- Not schema properties (accepted only because additional properties are allowed): `fidelity`, `ocr_review`, `review`, `section`, `tag_check`, `tagged_by`, `verify`.  Phase D wrote `section`/`fidelity`; Phase E wrote `verify` (status, agree, models, judge, judge2, check), `review` (all answers when unverified), `tagged_by`, `tag_check`, `ocr_review`.
- Status squeezed into `tags`: needs_review 190, vision-read 304, vision-fixed 13, score-split 121, national 309.  Pipeline states, not content tags; `verify.status` already carries the answer state.
- GAOKAO-Bench / MM paper names land in `tags` as raw Chinese strings (10 distinct, 309 uses): a paper id, not a tag.
- `answer_src` {'official': 612, 'llm-checked': 990}: `llm-checked` covers every textbook exercise (the PEP books print no answers) -- 2 agreeing AI solutions, not a key; `solutions[].src` {'official': 612, 'llm-checked': 3121}; AI solutions carry `model`, `method`, `answer`, `agrees` (the last two are not in the schema's solution object).
- `verify.status` {'verified': 1552, 'official-only': 12, 'disagree': 38}: no schema field; `quality` (now filled) depends on it.
- `difficulty` / `score_dist` 0 %: no Beijing biology score distribution is published per item (never invented).
- Textbook items: `year` and `score` absent by nature; `time_s` is a flat 180 s suggestion -- MEASURED in F.1 this flat time is what makes 3 x 30-min probes too short for this bank (set cover >= 85 min).
- `knowledge.jsonl` gained `weight`, `weight_n`, `weight_src` (bin/kb_weight.py); `weight_n`/`weight_src` are not in knowledge.schema.json.

## Proposed changes (backward-compatible additions -- NOT applied here)

1-8 as 1-chemtry.md / 1-physics.md (status object, declared `section`/`fidelity`, db `paper`, figure objects with origin, answer null via status, schema version, `answer_kind`, `units`), plus:
9. `verify` object in item.schema.json: {status: verified|official-only|disagree, agree, models[], judge, judge2, check} -- the E.1 record every subject writes.
10. solution object: optional `answer` (that solver's final answer) and `agrees` (bool).
11. `time_s_src` enum paper-rule|flat|measured so the probe can prefer measured times (F.1 finding).
12. knowledge.schema.json: optional `weight_n` (int), `weight_src` (string).

Why not applied: one shared schema file and six D.3 rounds run in parallel (06-11); the union is one change for the plan author (same reason as chemtry/physics).
