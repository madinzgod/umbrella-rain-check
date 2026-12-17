import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# v1 revised: tighten the neglected-partner premise. The
# umbrella is clutched in the storm, then left dripping in the
# hallway, so it trades up for company that holds it year-round.
LINE = (
    "You only hold me when it rains, then leave me dripping in "
    "the hallway, so I moved in with the coat rack: he holds me "
    "all year."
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
