#!/usr/bin/env python3
"""Step 3 of the reviewer's check (EXPECTED-ADDENDUM-48): addendum 48 equals addendum 41 outside the marked ranges.
Usage: python check_48_against_41.py EXPECTED-ADDENDUM-41.md EXPECTED-ADDENDUM-48.md   (prints OK or fails)"""
import hashlib, re, sys

a41_bytes = open(sys.argv[1], "rb").read()
a41 = a41_bytes.decode().splitlines()
text = open(sys.argv[2], encoding="utf-8").read()
body = text.split("<!-- BEGIN ADDENDUM 41, PUBLIC FORM -->\n", 1)[1].split("\n<!-- END ADDENDUM 41, PUBLIC FORM -->", 1)[0]
marker = re.compile(r"\[lines? (\d+)(?:[–-](\d+))? of addendum 41 held until MAIN COORDINATOR's release; "
    r"addendum 41 sha256 ([0-9a-f]{64})\]")
line = 1
for row in body.splitlines():
    m = marker.fullmatch(row)
    if m:
        first, last = int(m[1]), int(m[2] or m[1])
        assert first == line, ("a marked range out of place", first, line)
        assert m[3] == hashlib.sha256(a41_bytes).hexdigest(), "the marker names another addendum 41"
        line = last + 1
        continue
    assert row == a41[line - 1], ("differs from addendum 41 at its line", line, row)
    line += 1
assert line == len(a41) + 1, ("addendum 48 stops early", line, len(a41))
print(f"OK: addendum 48 equals addendum 41 (sha256 {hashlib.sha256(a41_bytes).hexdigest()}) outside the marked ranges")
