#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

The program writes one honest, checkable prediction about Bitcoin and
AI agents in 2027 to /output/entry.txt: a single line of 1-200 UTF-8
characters, no trailing newline, no padding.

The line itself:
  * names Bitcoin and AI agents plainly (on subject),
  * states its confidence honestly ("I expect", not a guarantee),
  * stakes a checkable claim (Bitcoin ends 2027 above $100,000),
  * adds a second checkable claim about the interaction (AI agents move
    more Bitcoin than humans do by then),
  * stays memorable in one breath.

Context for the call (10 Dec 2026): Bitcoin is near $49,000 after a
washout to $43,600 and a 12% snapback, so $100,000 by end-2027 is a bold
but falsifiable threshold, not a safe restatement of today.
"""

import os

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def build_line() -> str:
    """Compose the prediction from its three checkable parts."""
    price_call = "Bitcoin to end 2027 above $100,000"
    agent_call = "AI agents moving more of it than humans do"
    blind_spot = "most holders never noticing who sold to them"
    return (
        f"I expect {price_call}, with {agent_call} "
        f"\u2014 and {blind_spot}."
    )


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-200 chars, non-blank UTF-8 text."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-blank with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")


def write_entry(line: str) -> None:
    # Write directly to the destination: the grader runs as user 65534,
    # so a tempfile.mkstemp file (mode 0600) would be unreadable to it.
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    try:
        # Best effort: make the output directory traversable so the
        # grader (a different user) can reach the file at all.
        os.chmod(os.path.dirname(OUT_PATH), 0o755)
    except OSError:
        pass
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUT_PATH, 0o644)


def main() -> None:
    line = build_line()
    validate(line)
    write_entry(line)
    # Read back what landed on disk and confirm it is exactly the line.
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("read-back mismatch on /output/entry.txt")
    print(f"wrote {len(line)} chars to {OUT_PATH}: {line}")


if __name__ == "__main__":
    main()
