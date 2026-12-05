"""Bitcoin Price Tomorrow: One Number, One Reason - make.fun entry.

Writes one exact Bitcoin price call with one sentence of reasoning to
/output/entry.txt. Standard library only; no network, no secrets.
The call is for the Binance BTC/USDT daily close at 00:00 UTC on
7 December 2026 (the day after the entry deadline).
"""

import os

CALL = (
    "Binance BTC/USDT close, 00:00 UTC 7 Dec 2026: $45,500. "
    "With US spot ETFs shut Sunday after $1.25B of Dec 3-4 outflows and "
    "$3.91B in long liquidations flushed, short-covering retests Friday's "
    "close off Saturday's capitulation low."
)


def main() -> None:
    if not 1 <= len(CALL) <= 280:
        raise ValueError(f"call must be 1-280 characters, got {len(CALL)}")
    if not CALL.strip():
        raise ValueError("call must not be only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
