# One emoji for the market today.
#
# Market, 5 Dec 2026: BTC $42,493.50 at 23:25 WIB, down from ~$44,418 this
# morning and ~$52,311 on 4 Dec — a steep multi-day selloff, a bloodbath day.
# The sharpest single-glyph read on that is the blood drop: traders call a
# day like this a bloodbath, and nothing else says it in one character.
# Not the modal chart-down pick, not a generic RIP, not a vague melting mood.
# Deterministic: writes exactly one emoji, no trailing newline, exit 0.

import os

EMOJI = "\U0001fa78"  # 🩸 blood drop — bloodbath day

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
