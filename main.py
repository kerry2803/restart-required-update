"""Restart Required to Update — make.fun one-liner entry.

Writes the champion popup line to /output/entry.txt.
Champion C8 of a 10-candidate pairwise mock-judge tournament.
"""
import os

ENTRY = "Restart required. You deploy to 12,000 users in 9 minutes, the rollback plan is in an unsaved tab, and the update takes 24 — your manager learns about it from Twitter."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read back and enforce the 1-199 character gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 199, "entry outside 1-199 character gate"


if __name__ == "__main__":
    main()
