import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# v5, stronger premise: escalating concrete harm only an
# umbrella in a crowd can do, then the blame flipped onto it.
# Vanishing becomes fleeing the scene before the lawsuit,
# which is a sharper motive than any complaint.
LINE = (
    "You poked three strangers, nearly blinded a toddler, then "
    "called me the clumsy one — I left before the lawsuit."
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
