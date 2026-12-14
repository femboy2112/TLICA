"""Replay the six experiments. --emit prints one receipt without writing it."""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
WITNESSES = ("dynamics", "imprinting", "societas", "bridge", "reconcile", "experiments")
PARENT = HERE.parent / "principia_observatoris" / "verify.py"
spec = importlib.util.spec_from_file_location("observer_replay", PARENT)
observer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(observer)


def run(name, *args):
    return subprocess.check_output([sys.executable, "-IB", str(HERE / (name+".py")), *args],
                                   cwd=HERE)


def check(name, expected, actual):
    if expected != actual:
        raise ValueError(f"Receipt mismatch for {name}. Review --emit {name} and diff.")


def raw_audit(payload, panels):
    """Check the exported raw data separately from the generating process."""
    hashes = {k: sha256() for k in panels}
    seen = {k: set() for k in panels}
    total = 0
    for line in payload.splitlines(keepends=True):
        record = json.loads(line, object_pairs_hook=observer.unique)
        panel = record["panel"]
        hashes[panel].update(line)
        cell = tuple(record["factors"])
        if len(cell) != 6 or not set(cell) <= {-1, 1} or cell in seen[panel]:
            raise ValueError("bad or duplicate cell")
        seen[panel].add(cell)
        if record["aligned"] != cell[0] or len(record["m"]) != 12:
            raise ValueError("alignment or policy coverage")
        for rows in record["m"].values():
            if len(rows) != 8 or any(len(row) != panels[panel]["actors"] for row in rows):
                raise ValueError("bad trajectory dimensions")
            total += sum(map(len, rows))
    for k in panels:
        if len(seen[k]) != 64 or hashes[k].hexdigest() != panels[k]["raw_sha256"]:
            raise ValueError(f"raw export mismatch for {k}")
    if total != 122880:
        raise ValueError("incomplete panel")
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", choices=WITNESSES)
    args = parser.parse_args()
    if args.emit:
        sys.stdout.write(observer.canonical(run(args.emit)))
        return
    receipts = HERE / "receipts"
    if {p.stem for p in receipts.glob("*.json")} != set(WITNESSES):
        raise SystemExit("unexpected receipt inventory")
    for name in WITNESSES:
        expected = (receipts / (name+".json")).read_text(encoding="utf-8")
        actual = observer.canonical(run(name))
        check(name, expected, actual)
        if name == "experiments":
            total = raw_audit(run(name, "--raw"), json.loads(expected)["panels"])
            print(f"PASS raw export: {total} synthetic predictions, all digests match")
        print(f"PASS {name}: canonical JSON matches", flush=True)


if __name__ == "__main__":
    main()
