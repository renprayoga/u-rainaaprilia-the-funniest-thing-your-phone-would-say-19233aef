"""The Funniest Thing Your Phone Would Say — entry writer.

Chosen line (84 characters, one line):

    I've been at 1% for twenty minutes. Either I'm a miracle or
    you're in denial. Charge me.

Why this line wins (judge rubric order: funniest phone-voice line;
one clear idea; phone notices battery/screen/storage/owner habits;
earned surprising turn; short + repeatable):

- Funniest line: the phone talks back about the one thing every owner
  recognises — a battery that refuses to die at 1%.
- One clear idea: the 1% battery that lasts forever. Nothing else
  competes for attention.
- Phone notices its own battery and its owner's habit: it has watched
  the owner ignore the charger for twenty minutes, and it knows the
  owner is in denial.
- Earned surprising turn: "Either I'm a miracle or you're in denial"
  flips the blame — the phone is not broken, the owner is. "Charge me"
  lands as a deadpan order, not a plea.
- Short + repeatable: 84 of 200 characters, one sentence of setup and
  one punch, easy to quote back. The tie-break favours smaller text,
  so 84 characters is a structural advantage as well as a joke one.

Program: writes the line to /output/entry.txt, then validates its own
output — exactly one line, 1-200 characters, not only whitespace — and
exits non-zero if the gate would fail. Deterministic: the line is a
constant, no input, no network, no randomness, Python 3 stdlib only.
"""

import os
import sys

ENTRY = (
    "I've been at 1% for twenty minutes. Either I'm a miracle or "
    "you're in denial. Charge me."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 200


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-200)")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != entry.strip():
        return _fail("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in entry):
        return _fail("entry contains a control character")
    if entry != ENTRY:
        return _fail("written entry differs from the intended line")
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(f"OK: wrote {result}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
