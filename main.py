import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# v6, strongest premise: the one creature that spends every
# storm in the rain has never actually felt it. Vanishing is
# not betrayal or flight, it is a first shower after a hundred
# storms of keeping someone else dry. Sad, funny, and only an
# umbrella could say it.
LINE = (
    "I've kept you dry through a hundred storms and never felt "
    "rain myself, so I slipped out for my first shower."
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
