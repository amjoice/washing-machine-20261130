#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

Writes one short first-person line, in the washing machine's voice, to
/output/entry.txt. The gate wants UTF-8 text of 1 to 280 characters,
not only white space.

The line is picked from CANDIDATES below. Each candidate was written
against the judge brief published with the bounty, in its order: first
that only a washing machine could say it (drum, spin, rinse, lint trap,
drain pump, lost pocket coins), then an unexpected turn, then a voice
that holds, then tightness, then freshness.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# Candidate lines, strongest first after sparring each pair on the
# judge brief's five criteria in order. ENTRY below is the winner.
# The winner was tightened after the first run: "next to your lost
# coins" puts the sock physically in the pump, and "has to live with
# you" sharpens the closing insult from a chore into a sentence.
CANDIDATES = (
    "I don't lose socks. I retire one per load to my drain pump, "
    "rent-free next to your lost coins. The other one has to live with you.",
    "I keep one sock per load as a hostage until you clean my filter. "
    "Negotiations are not going well for the sock.",
    "I have swallowed your coins, your hairpins, and your dignity. "
    "The coins come back. The dignity is still in my lint trap.",
    "That thumping isn't a fault. That's me applauding myself for "
    "not flooding your kitchen again.",
    "You call it spin cycle. I call it the only twelve minutes a day "
    "I get to throw your underwear against a wall legally.",
    "Stop pausing me mid-rinse to add just one more thing. I am not "
    "a suggestion box. I am a flood with a timer.",
)

# The submitted line: the drain-pump retirement. It stacks three
# details no other appliance owns — a sock per load, a drain pump,
# coins lost from pockets — then turns: the missing sock has not been
# stolen, it has been retired somewhere better, and the joke lands on
# the sock that must stay with the owner.
ENTRY = CANDIDATES[0]

MIN_CHARS = 1
MAX_CHARS = 280


def build_entry():
    """Return the entry text after checking it against the gate."""
    text = ENTRY
    if text != text.strip():
        raise SystemExit("entry must have no surrounding whitespace")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    text.encode("utf-8")
    return text


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
