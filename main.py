import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# Stronger than the v6 first-shower line: v6 is a sweet,
# wistful premise (never felt rain, slipped out for a first
# shower) that asks the judge to feel for the umbrella. This
# version trades wistful for visual slapstick that only an
# umbrella can do: the wind flips it inside out -- the one
# humiliating shape unique to umbrellas -- the owner laughs
# AND takes a photo, so the betrayal is documented, not just
# felt. Then the twist pays off that exact shape: an
# inside-out umbrella already looks like a satellite dish,
# so vanishing becomes a career change to a dish "with
# better reception" -- a pun that lands because the flipped
# canopy really is dish-shaped. Concrete scene, escalating
# insult, visual twist, instead of a mood.
LINE = (
    "The wind flipped me inside out, you laughed and took a "
    "photo, so I stayed that way and left to become a "
    "satellite dish with better reception."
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
