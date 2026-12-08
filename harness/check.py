"""Run the probes in harness files and report which still hold.

Usage (from the project folder):

    python harness/check.py                 every file in harness/products
    python harness/check.py strictdoc git   only these

A probe is one line inside a fenced block that opens with ```probes :

    command and arguments => text that must appear in the output
    command and arguments =!> text that must not appear in the output

Probes only read. Each command runs without a shell, so pipes and redirects
do not work, and that is on purpose. The exit code of the command is ignored
(many tools exit non-zero when they print their usage); only the text counts.

Exit code of this script: 0 if nothing failed, 1 if any probe failed.
"""

import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCTS = HERE / "products"
LINE = re.compile(r"^(.*?)\s+(=>|=!>)\s+(.*)$")


def read_probes(text):
    """Yield (command, must_appear, expected_text) for each probe line."""
    inside = False
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("```"):
            inside = line == "```probes"
            continue
        if not inside or not line or line.startswith("#"):
            continue
        found = LINE.match(line)
        if found:
            yield found.group(1), found.group(2) == "=>", found.group(3)


def run(command):
    """Return the command's combined output, or None if it is not installed."""
    parts = shlex.split(command)
    program = shutil.which(parts[0])
    if program is None:
        return None
    try:
        done = subprocess.run(
            [program] + parts[1:],
            capture_output=True,
            stdin=subprocess.DEVNULL,
            timeout=120,
        )
    except subprocess.TimeoutExpired:
        return ""
    return (done.stdout + done.stderr).decode("utf-8", errors="replace")


def main(names):
    # Tools installed in the same environment as this Python are found first.
    os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ.get("PATH", "")

    files = [PRODUCTS / (n + ".md") for n in names] if names else sorted(PRODUCTS.glob("*.md"))
    ok = failed = not_run = 0
    for path in files:
        if not path.exists():
            print(f"{path.stem}: no such harness")
            failed += 1
            continue
        probes = list(read_probes(path.read_text(encoding="utf-8")))
        print(f"{path.stem}: {len(probes)} probes" if probes else f"{path.stem}: no probes (recalled, not checked)")
        for command, must_appear, expected in probes:
            output = run(command)
            sign = "=>" if must_appear else "=!>"
            if output is None:
                not_run += 1
                print(f"  not run  {command}   (program not found)")
            elif (expected in output) == must_appear:
                ok += 1
                print(f"  ok       {command} {sign} {expected}")
            else:
                failed += 1
                print(f"  FAILED   {command} {sign} {expected}")
    print(f"\n{len(files)} files: {ok} ok, {failed} failed, {not_run} not run")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
