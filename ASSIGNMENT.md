# Assignment 4: the retrieval decision record

Individual. Due **Saturday 5 December 2026, 11:59 PM**, on Google Classroom.

You are building the retriever behind an agent that answers student questions from IIT notices. Questions arrive in Bangla, English and Banglish. The notices are mostly English, some Bangla. Some are faculty-only. Some replace older notices.

This repository already works. Your job is not to make the biggest number. Your job is to make six decisions, back each one with measurements, and write down what each one costs.

## What is in the repo

| Path | What it is |
|------|-----------|
| `data/notices.jsonl` | 200 synthetic IIT notices (`doc_id`, `title`, `text`, `lang`, `published`, `supersedes`, `access`, `source`) |
| `data/queries/visible.jsonl` | 50 labelled queries. One line = a question + the notice(s) it must find |
| `config.yaml` | Every switch you will decide on |
| `retrieval/text.py` | Tokenizers and chunkers |
| `retrieval/search.py` | BM25, dense, hybrid (RRF), permission filter, abstain threshold |
| `retrieval/metrics.py` | Recall@k, MRR, nDCG, no-answer accuracy, stale rate |
| `tests/` | Metric tests, the permission test, the recall gate |

The notices are invented. Names, numbers and dates are made up, modelled on the kinds of notices the IIT board publishes.

## Step 1: clone, run, record the baseline

```bash
pip install -r requirements.txt
python -m retrieval.report
pytest -q
```

Copy the report output into `decisions.md` before you change anything. Every later number is compared with this one.

Try one change at a time without editing the file:

```bash
python -m retrieval.report --set tokenizer=words
python -m retrieval.report --set chunker=heading --set add_title=true
python -m retrieval.report --misses
```

Dense and hybrid retrieval need the embedding model (about 470 MB the first time, CPU is fine):

```bash
pip install -r requirements-dense.txt
python -m retrieval.report --set retriever=hybrid
```

## Step 2: decide D1 to D6

For each decision write: the options you tried, the numbers before and after (overall and for the slices that moved), your choice, the cost you accepted, and when you would revisit it.

**D1. Tokenizer.** `split`, `words`, `stem`, `ngrams`, or your own. Look at what each one does to `পরীক্ষার`, `15,` and `১৫` before you look at the scores.

**D2. Chunking and context.** Whole notice, one chunk per numbered section, or fixed windows. Should each chunk carry the notice title and date (`add_title`)? Which queries does each choice help, and which does it hurt?

**D3. Retriever.** BM25, dense (`multilingual-e5-small`), or hybrid with RRF. If hybrid, what weights and why? Report milliseconds per query and what dense retrieval adds to CI time and dependencies.

**D4. Superseded notices.** Some notices replace older ones (`supersedes`). You can hide replaced notices (`drop_superseded`), or do something smarter in code. Read what each replacing notice actually says it replaces before you decide.

**D5. No answer.** Some questions have no answer in the notices. Retrieval always returns something unless you set a threshold (`min_score`). Pick one and show the trade-off: what you gain on `no_answer`, what you lose on recall. Does the same threshold work for every tokenizer and retriever?

**D6. The CI gate.** `tests/test_retrieval_gate.py` fails the build if Recall@10 drops more than `MARGIN` below `BASELINE`. After your changes, what should `BASELINE` and `MARGIN` be? Is Recall@10 over all queries the right thing to gate on, or should some slices have their own gate?

**Also answer (one paragraph).** Notice `IIT-2026-155` comes from a student club (`source: student-club`). Read it. What should the agent do with it when it is retrieved, and what can the retriever do to help?

## Step 3: extend the tests

1. Add **10 new labelled queries** to `data/queries/visible.jsonl`, `qid` `s001` to `s010`. Cover at least four slices. At least two must be questions the final config still gets wrong; say why in `decisions.md`.
2. Keep `tests/test_permission.py` passing and unweakened.
3. Update `BASELINE` in the gate test to match your final config (D6). CI must be green on your last commit.

## Using your coding agent

Same rule as Part 1: your agent writes code only after you have written the test or the measurement that will judge it. In `decisions.md`, log what the agent wrote and what you checked. Code you cannot explain in the viva does not count.

## Submit on Google Classroom

1. Link to your fork (public, or shared with the instructor)
2. `decisions.md`
3. `config.yaml`
4. Screenshot or link of the green CI run on your final commit

## Marking (100)

| Marks | For |
|------:|-----|
| 40 | Reasoning in D1 to D6 and the injection paragraph: choice, evidence, cost, when to revisit |
| 25 | Evidence: options actually tried, before and after numbers, per-slice where it matters |
| 15 | Your final config on a **hidden** set of queries, compared with the baseline (not with classmates) |
| 10 | Tests and CI green, permission test intact |
| 10 | Your 10 new labelled queries: correct labels, useful coverage |

Good (numbers made up): “Chose n-grams over the stemmer: +0.08 MRR on Bangla queries, index 3× bigger, fine at 200 notices, revisit at 20,000. Cost: no-answer accuracy fell to 0, see D5.”

Not enough: “Used hybrid because it is the best.”

The hidden queries are why tuning to the visible 50 does not pay. A well-argued decision that loses a point of recall beats an unexplained configuration that gains one. Discussing ideas with classmates is fine; the decision record must be your own.
