# hskb -- Beijing high school question and knowledge-point bank

Content repo for study plans 06-11 (code lives in the study repo: `bin/kb.py`, `bin/mastery.py`).
Cloned at `study/kb`.  Binary sources (pdf, images, audio) are in git-lfs (`.gitattributes`).

## Layout (one dir per subject: math physics chemtry biology chinese english)

    <subject>/knowledge.jsonl      knowledge points: {id: "<subject>.K.<n>[.<n>...]", name, parent, level, weight, prereq}
    <subject>/textbooks.jsonl      textbook sections -> knowledge ids: {edition, book, chapter, section, title, knowledge}
    <subject>/syllabi.jsonl        teaching / exam syllabus documents and whether each exists
    <subject>/sources.jsonl        one row per paper / book / page fetched: {id, kind, rank, url, path, sha256, status}
    <subject>/raw/<source>/        original files (LFS)
    <subject>/ocr/<source>/        MinerU markdown + figure crops (bin/kb.py ocr)
    <subject>/items/<source>.jsonl questions: {id: "<subject>.<source>.<year>.<q>", knowledge: [...], time_s, answer,
                                   stem, choices, solutions, difficulty, quality, ...}
    <subject>/passages.jsonl       shared reading passages (chinese, english)
    schema/*.schema.json           JSON Schema 2020-12 for items, knowledge points, sources

## Tools (run from the study repo root)

    python3 bin/kb.py check <subject>   # schema, id uniqueness across the kb, LFS, answers; --render = MathJax check
    python3 bin/kb.py new-id <subject> <source> <year> <q>
    python3 bin/kb.py load              # -> kb/kb.duckdb (not committed)
    python3 bin/mastery.py weak  --user U --subject S
    python3 bin/mastery.py probe --user U --subject S --minutes 30
