"""Funniest Late Excuse: One Sentence, Judged.

Writes a single funny excuse for arriving late to a meeting, one
sentence, 1-199 characters, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure stdlib, deterministic: every run
writes the exact same bytes.
"""

import os

LINE = "Sorry I'm late \u2014 my GPS rerouted me through a wedding, a parade, and one very confident goat who refused to negotiate right of way."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Echo the line so the harness log shows exactly what was graded.
    print(LINE)

if __name__ == "__main__":
    main()
