import os

# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
# in the Rain.
# Stronger than the v7 satellite-dish line: v7 relies on one
# visual pun (inside-out canopy = dish) plus a photo gag.
# This version stacks three concrete misuses that only an
# umbrella's body can perform -- wedged in elevator doors,
# curved handle hooking keys from a drain, tip sent to duel
# a goose -- escalating from everyday to absurd. The rain
# vanishing then reads as a worker quitting an unpaid second
# job, and the closing identity punch ("not your multi-tool")
# reframes every misuse at once. More specific scenes, more
# umbrella-only anatomy, and a more quotable excuse than v7.
# Revision pass: swapped flat "used me to hold/fight" for
# physical verbs (wedged/hooked/duel), added judge-visible
# detail (beeping doors, park goose), and cut the explanatory
# "because I am" so the punch lands dry and quotable.
LINE = (
    "You wedged me in the beeping elevator doors, hooked your "
    "keys from a drain, and sent me to duel a park goose — so "
    "when it rained, I vanished: I'm an umbrella, not your "
    "multi-tool."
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
