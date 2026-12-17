import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# v2, stronger premise: drop the relationship frame entirely.
# Owners really do leave wet umbrellas upside down to dry, and
# an open umbrella already looks like a bat. The vanishing is
# the bat waking up and remembering it can fly, so the excuse
# is visual, umbrella-only, and lands in one beat.
LINE = (
    "You left me upside down to dry like a dead bat; I woke up, "
    "remembered I had wings, and flew."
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
