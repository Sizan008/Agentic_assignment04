"""Print retrieval metrics for the current config.

    python -m retrieval.report
    python -m retrieval.report --set tokenizer=ngrams --set chunker=heading
    python -m retrieval.report --misses
"""
import argparse

import yaml

from .metrics import evaluate, load_queries
from .search import load_retriever


def parse_sets(pairs):
    return {k: yaml.safe_load(v) for k, v in (p.split("=", 1) for p in pairs)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--queries", default="visible.jsonl")
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--set", action="append", default=[], help="override a config key, e.g. bm25.k1=1.2")
    ap.add_argument("--misses", action="store_true", help="list queries that missed a relevant notice")
    args = ap.parse_args()

    r = evaluate(load_retriever(args.config, parse_sets(args.set)), load_queries(args.queries), k=args.k)
    print(f"queries {r.n}   Recall@{args.k} {r.recall:.3f}   MRR {r.mrr:.3f}   nDCG@{args.k} {r.ndcg:.3f}   "
          f"no-answer {r.no_answer:.2f}   stale {r.stale:.2f}   {r.ms_per_query:.1f} ms/query\n")
    print(f"{'slice':<16}{'n':>4}{'recall':>9}{'MRR':>8}{'stale':>8}{'no-ans':>8}")
    for s, m in sorted(r.by_slice.items()):
        cell = lambda key: f"{m[key]:.2f}" if key in m else "-"
        print(f"{s:<16}{m['n']:>4}{cell('recall'):>9}{cell('mrr'):>8}{cell('stale'):>8}{cell('no_answer'):>8}")
    if args.misses:
        print("\nmisses:")
        for x in r.misses:
            print(f"  {x['qid']}  {x['query']}\n      want {x['want']}  got {x['got']}")


if __name__ == "__main__":
    main()
