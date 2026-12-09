import os

# SOL lowest-price call (9 Dec 2026 ~02:50 UTC, SOL ~$59.70,
# 24h low $58.58, -17% in 7 days, Fed decision today):
# one exact number, a sweep below the prior low, no range/hedging.
ENTRY = (
    "$57.42 — SOL raids the stop cluster under its $58.58 low when "
    "Fed-day volatility liquidates leveraged longs, prints the wick, "
    "then reclaims $59 within the hour."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
