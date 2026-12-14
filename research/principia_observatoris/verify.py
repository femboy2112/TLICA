"""Replay the finite observer witnesses without modifying their receipts.

Run make check-observer from the repository root. To review one proposed
receipt, run python3 -I verify.py --emit NAME from this directory and inspect
the diff before replacing receipts/NAME.json. Validation never refreshes files.
"""
import argparse
import difflib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
RECEIPTS = HERE / "receipts"
WITNESSES = ("replay", "carrier", "veritas", "identitas", "caloris",
             "voluntas", "frames", "deadlines", "packing", "minerva", "coordination")
SELF_CHECKS = ("testbed.py", "shared_ground/verify.py")


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def canonical(raw):
    result = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(result, dict) or not result or result.get("status", "PASS") != "PASS":
        raise ValueError("expected a nonempty successful result object")
    return json.dumps(result, allow_nan=False, indent=2, sort_keys=True) + "\n"


def execute(script):
    flags = ["-I", "-B"] + ["-O"] * sys.flags.optimize
    return subprocess.run([sys.executable, *flags, str(HERE / script)],
                          cwd=HERE, check=True, stdout=subprocess.PIPE,
                          encoding="utf-8").stdout


def check(name):
    expected = (RECEIPTS / (name + ".json")).read_text(encoding="utf-8")
    actual = canonical(execute(name + ".py"))
    if expected != actual:
        delta = difflib.unified_diff(expected.splitlines(True), actual.splitlines(True),
                                     fromfile="receipts/" + name + ".json",
                                     tofile=name + ".py stdout")
        sys.stderr.writelines(delta)
        raise ValueError("receipt mismatch")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", choices=WITNESSES,
                        help="print one fresh canonical receipt without writing files")
    args = parser.parse_args()
    if args.emit:
        sys.stdout.write(canonical(execute(args.emit + ".py")))
        return
    files = {p.stem for p in RECEIPTS.glob("*.json")}
    if files != set(WITNESSES):
        raise SystemExit(f"Receipt inventory differs: {sorted(files ^ set(WITNESSES))}")
    for name in WITNESSES:
        try:
            check(name)
        except (ValueError, OSError, subprocess.CalledProcessError) as error:
            raise SystemExit(f"FAIL {name}: {error}") from error
        print(f"PASS {name}: canonical JSON matches", flush=True)
    for script in SELF_CHECKS:
        output = execute(script)
        if not output.startswith("PASS "):
            raise SystemExit(f"FAIL {script}: missing self-check confirmation")
        print(output, end="", flush=True)
    print(f"PASS observer: {len(WITNESSES)} receipt comparisons, "
          f"{len(SELF_CHECKS)} separate fixture replays")


if __name__ == "__main__":
    main()
