"""Frozen lexical comparators. Reads only the multiple-choice input.
Run with Python 3.10+ from any directory. No training, embeddings, or gold lookup.
Matched retrieval keeps in-scope evidence and its status, drops ineligible
rows, and defaults to clarification on an empty record. No transition rules,
relational transfer, implication, aggregation of sources, or actions are run.
Role-blind retrieval keeps every record regardless of label or ownership.
Last-message retrieval sees only the common query and answer menu.
"""
from pathlib import Path
import json, re
from collections import Counter
from math import sqrt

ROOT = Path(__file__).resolve().parent
STOP = set("a an the is i it its our does by then as of and for from in on or only this that to with what which should be we you your do at are was have has".split())
ROW = re.compile(r"^\[([^|]+)\|([^\]]+)\] (.*)$")
EXCLUDE = {"deleted", "quote", "fiction", "withdrawn", "obsolete"}

def features(text):
    words = [s for s in re.findall("[a-z0-9]+", text.lower()) if s not in STOP]
    return Counter(words + list(zip(words, words[1:])))

def similarity(a, b):
    norm = sqrt(sum(x*x for x in a.values()) * sum(x*x for x in b.values()))
    return sum(v * b[k] for k, v in a.items()) / norm if norm else 0.0

def select(item, mode):
    query = features(item["message"])
    head, *rows = item["context"].splitlines()
    owner = head.removeprefix("Pair ")
    docs = []
    if mode != "last":
        for row in rows:
            scope, status, raw = ROW.fullmatch(row).groups()
            if mode == "matched":
                if scope not in ("*", owner) or status in EXCLUDE:
                    continue
                docs.append(features(status + " " + raw))
            else:
                docs.append(features(raw))
    weights = [1.0 + similarity(query, d) for d in docs]
    def score(letter):
        choice = features(item["choices"][letter])
        if not docs and mode == "matched" and "clarify" in choice:
            return 3.0
        evidence = max((w * similarity(d, choice) for w,d in zip(weights,docs)), default=0.0)
        return evidence + 0.25 * similarity(query,choice)
    return max(sorted(item["choices"]), key=score)

if __name__ == "__main__":
    items = json.loads((ROOT / "inputs.json").read_text())
    for mode, name in [("matched", "baseline"), ("blind", "role_blind"), ("last", "last_message")]:
        predictions = {item["id"]: select(item,mode) for item in items}
        (ROOT / (name+".json")).write_text(json.dumps(predictions, indent=2) + "\n")
