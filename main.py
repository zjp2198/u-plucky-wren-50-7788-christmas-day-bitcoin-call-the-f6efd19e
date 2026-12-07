#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes one tight English Bitcoin outlook (796 characters, within the
1-800 gate) to /output/entry.txt: where BTC stands now, the drivers
that matter into Christmas Day 2026, and one price call with a range
and a stated confidence. Deterministic: the same bytes on every run.
Figures are as of 7 December 2026 (CoinGecko/Farside/CME FedWatch
via public market coverage that day).
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters.
MIN_CHARS = 1
MAX_CHARS = 800

ENTRY = (
    "Bitcoin trades near $48,000 on 7 December, after a violent washout: "
    "$60,400 at the end of November, a $40,864 low on 5 December, a 7.9% "
    "rebound on 6 December. The damage is real: US spot ETFs lost a "
    "record $6.2bn in November and $1.25bn on 3-4 December alone. But "
    "much of the selling was forced: $3.6bn of positions liquidated in "
    "24 hours. The Fed hikes to 4.00-4.25% on 9 December, already 99% "
    "priced, so the surprise must come from Chair Warsh's guidance or "
    "10 December CPI. With ETF flows the swing factor and year-end "
    "liquidity thin, the bounce extends but does not reclaim $60,000. "
    "Call: $52,000 on Christmas Day 2026, range $45,000-$58,000, "
    "confidence 55%. Wrong if ETF outflows resume above $500m a day or "
    "CPI runs hot and Warsh signals more hikes; right if flows turn "
    "positive for a week."
)


def main() -> None:
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip: the bytes on disk must be exactly the entry, no added
    # newline or encoding surprise, so both grader runs grade the same text.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not round-trip"
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
