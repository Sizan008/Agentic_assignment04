# Decision record

Name:
Roll:
Fork URL:

## Baseline (before any change)

```
paste the output of: python -m retrieval.report
```

## D1. Tokenizer

| Option | Recall@10 | MRR | Slices that moved |
|--------|----------:|----:|-------------------|
| split (baseline) | | | |
| | | | |

**Choice:**
**Why:**
**Cost accepted:**
**Revisit when:**

## D2. Chunking and context

| Option | Recall@10 | MRR | Slices that moved |
|--------|----------:|----:|-------------------|
| whole (baseline) | | | |
| | | | |

**Choice:**
**Why:**
**Cost accepted:**
**Revisit when:**

## D3. Retriever

| Option | Recall@10 | MRR | ms / query | Slices that moved |
|--------|----------:|----:|-----------:|-------------------|
| bm25 (baseline) | | | | |
| | | | | |

**Choice:**
**Why:**
**Cost accepted:**
**Revisit when:**

## D4. Superseded notices

**Options tried:**
**Numbers (stale rate, recall):**
**Choice:**
**Cost accepted:**
**Revisit when:**

## D5. No answer

| min_score | no-answer | Recall@10 |
|----------:|----------:|----------:|
| 0 (baseline) | | |
| | | |

**Choice:**
**Why:**
**Cost accepted:**
**Revisit when:**

## D6. The CI gate

**BASELINE:**          **MARGIN:**
**What the gate checks and why:**
**What it would miss:**

## The club notice (IIT-2026-155)

## My 10 new queries

| qid | query | relevant | slice | final config gets it? |
|-----|-------|----------|-------|-----------------------|
| s001 | | | | |

Two the final config still gets wrong, and why:

## Final result

```
paste the output of: python -m retrieval.report   (final config)
```

## Agent log

| What I asked the agent to write | Test or measurement I wrote first | What I checked |
|---------------------------------|-----------------------------------|----------------|
| | | |
