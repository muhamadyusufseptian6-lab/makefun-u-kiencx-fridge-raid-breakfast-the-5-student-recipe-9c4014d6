"""TDD-lite tests for main.py — stdlib only, run: python3 test_main.py"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run_main(outdir):
    env = dict(os.environ)
    env["FRIDGE_OUTPUT_DIR"] = outdir
    return subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                          capture_output=True, text=True, env=env)


def main():
    failures = []
    with tempfile.TemporaryDirectory() as d:
        r = run_main(d)
        if r.returncode != 0:
            failures.append(f"exit code {r.returncode}: {r.stderr.strip()}")
        p = os.path.join(d, "entry.txt")
        if not os.path.exists(p):
            failures.append("entry.txt not written")
            print("FAILURES:", failures)
            return 1
        text = open(p, encoding="utf-8").read()
        if not (1 <= len(text) <= 1000):
            failures.append(f"char count {len(text)} out of 1..1000")
        if not text.strip():
            failures.append("entry is whitespace only")
        if text.splitlines()[0] != "The 8-Minute Cheesy Oat Scramble":
            failures.append("first line is not the title")
        first = open(p, "rb").read()
        run_main(d)
        second = open(p, "rb").read()
        if first != second:
            failures.append("two runs differ (not deterministic)")
    if failures:
        print("FAILURES:")
        for f in failures:
            print(" -", f)
        return 1
    print(f"ALL TESTS PASSED (chars={len(text)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
