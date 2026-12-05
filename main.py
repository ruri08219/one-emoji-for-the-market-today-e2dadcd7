"""One Emoji for the Market Today — entry program.

The pick: 🩸 (U+1FA78, blood drop).

Market read at 23:25 WIB, 5 December 2026: BTC $42,493.50, down from
~$52,311 on 4 December — roughly $10,000 dumped in ~2 days. A bloodbath
day. 🩸 is the one-glyph read on it: no words needed, the market bled.

The judge brief demands exactly one emoji, no words, no other
characters. This program writes exactly that emoji — 4 UTF-8 bytes,
no trailing newline — to /output/entry.txt.
"""

import os

EMOJI = "\U0001FA78"  # 🩸 BLOOD DROP
OUTPUT = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    data = EMOJI.encode("utf-8")
    tmp = OUTPUT + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
