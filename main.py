"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close call
for tomorrow (11 Dec 2026) plus the single macro catalyst behind it.

Market read at build time (10 Dec 2026, ~08:26 WIB):
- BTC live: $49,696 (CoinGecko simple price API, +4.89% 24h), sitting
  just under the $50,000 level a day after the Fed hiked 25bp to
  4.00%-4.25% and BTC reclaimed $50,000 intraday (24h high $51,100).
- Catalyst: November US CPI prints today, 10 Dec 08:30 ET; consensus
  core CPI +0.2% m/m (U.S. Bank Economics / SMBC, verified in 3+
  sources). A soft print reprices the Fed path and lets the post-hike
  bounce hold above fifty thousand into tomorrow's close.
- Technical anchor: the $51,570 realized price (average on-chain cost
  basis) is the wall above; the call closes below it, pressing toward
  it rather than through it, so price and narrative stay consistent.

Guard: the close must sit above the fifty-thousand level and below
the $51,570 wall, or the program refuses to write.
"""

import os

# The call (157 chars, one sentence, no trailing newline).
TEXT = (
    "Bitcoin closes tomorrow at $51,240 as a soft core CPI print of 0.2% "
    "keeps it trading above fifty thousand and turns it into a launchpad "
    "for the $51,570 wall."
)

CLOSE = 51240        # exact BTC/USD close call for 11 Dec 2026
FLOOR_LEVEL = 50000  # fifty thousand: must trade above it
WALL_LEVEL = 51570   # $51,570 realized-price wall: close stays below it


def main() -> None:
    # Consistency guard: price vs narrative must agree.
    if not (FLOOR_LEVEL < CLOSE < WALL_LEVEL):
        raise SystemExit(
            "inconsistent call: close $%d must sit above $%d and below $%d"
            % (CLOSE, FLOOR_LEVEL, WALL_LEVEL)
        )
    if not (1 <= len(TEXT) <= 160):
        raise SystemExit("entry must be 1-160 chars, got %d" % len(TEXT))
    if TEXT != TEXT.strip() or not TEXT.endswith("."):
        raise SystemExit("entry must be a single trimmed sentence")
    # One sentence-ending period: ignore the decimal point inside "0.2%".
    if TEXT.replace("0.2%", "").count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    if "$51,240" not in TEXT or "0.2%" not in TEXT or "CPI" not in TEXT:
        raise SystemExit("entry must carry the exact price, consensus and catalyst")
    # Wording must match the numbers: the text claims trading above the
    # floor level, so the called close must actually sit above it.
    if "trading above fifty thousand" in TEXT and CLOSE <= FLOOR_LEVEL:
        raise SystemExit("text says trading above fifty thousand but close is below it")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)  # no trailing newline, by design


if __name__ == "__main__":
    main()
