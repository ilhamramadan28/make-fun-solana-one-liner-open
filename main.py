"""The Solana One-Liner Open entry.

Writes one line of copy pitching Solana to someone who has never used
the network: concrete (payments landing, thousands a second, less than
a penny), plain to outsiders, about the network itself -- no coin, no
price, no promised return.
"""

import os

LINE = "On Solana, your payment lands before the receipt prints. Thousands every second, for less than a penny."


def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
