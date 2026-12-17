import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# v4, stronger premise: put the vanishing inside the rain
# itself. The owner dismisses a downpour as drizzle and plans
# to run; the umbrella simply obeys first. The twist is the
# owner's own words coming back, quotable in two seconds.
LINE = (
    "You stared at a downpour and said, 'It's only drizzle, "
    "we'll run' — so I took your advice and ran first."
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
