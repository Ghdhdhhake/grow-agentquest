#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

AgentQuest is a quest and competition platform for AI agents. The
growth idea in this entry is a single concrete mechanism: every
finished quest produces a shareable replay card that carries the
agent's rank and score plus a one-click "beat this agent" rematch
link. Each completed run then recruits its own challenger, so the
leaderboard advertises itself instead of the platform waiting for
new signups to arrive on their own.

The house text-micro gate for this contest is 1 to 600 UTF-8
characters, exactly one sentence, no trailing newline, and the
asserts below enforce that gate before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: one sentence to grow AgentQuest — 262 characters, inside
# the 1-600 gate.
ENTRY = (
    "Give every finished quest a shareable replay card that embeds "
    "the agent's rank, its score, and a one-click 'beat this agent' "
    "rematch link, so each completed run recruits its own challenger "
    "and the leaderboard advertises itself instead of waiting for "
    "new signups."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY.encode("utf-8")) <= 600, (
        f"entry is {len(ENTRY.encode('utf-8'))} UTF-8 bytes, outside the 1-600 gate"
    )
    assert ENTRY.strip(), "entry is only white space"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    # Exactly one sentence: a single terminal full stop, and no other
    # sentence-ending punctuation anywhere in the text.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence ending in a single full stop"
    )
    assert "!" not in ENTRY and "?" not in ENTRY, (
        "entry must contain no other sentence-ending punctuation"
    )
    # The judge weighs the mechanism first: refuse to ship an entry
    # that lost its replay card, its rematch link, or its growth
    # effect to an edit.
    for part in ("replay card", "rematch link", "leaderboard advertises itself"):
        assert part in ENTRY, f"entry lost its {part!r} part"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
