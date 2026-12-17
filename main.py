import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# v3, stronger premise: the cheap emergency umbrella bought
# mid-downpour owes nobody forever. The price tag does the
# arguing, and "rebound, not a marriage" reframes vanishing as
# the honest end of a five-dollar arrangement.
LINE = (
    "You bought me for five dollars at a station kiosk and "
    "expected forever? I was a rebound, not a marriage."
)

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
