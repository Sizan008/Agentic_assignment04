# IIT notice retrieval (Agentic Software Engineering, Assignment 4)

A small, tested retriever over 200 synthetic IIT notices in Bangla and English.
The brief is in [ASSIGNMENT.md](ASSIGNMENT.md). Your write-up goes in [decisions.md](decisions.md).

```bash
pip install -r requirements.txt          # BM25 only, no model download
python -m retrieval.report --save baseline   # metrics for config.yaml, saved
python -m retrieval.report --set tokenizer=stem --compare baseline
python -m retrieval.report --misses      # which queries failed
pytest -q                                # metric tests, permission test, recall gate
```

Dense and hybrid retrieval: `pip install -r requirements-dense.txt`, then
`python -m retrieval.report --set retriever=hybrid`. Embeddings are cached in `.cache/`.

```python
from retrieval.search import load_retriever
r = load_retriever()
r.search("CSE 4115 midterm kobe", user_role="student", k=5)
```

CI (`.github/workflows/retrieval.yml`) runs the tests and the report on every push.
