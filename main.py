#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

The competition asks for one sentence, at most 25 words, proving its
writer is definitely a human and not an AI agent trying to pass a test.
A comedy-editor judge weighs, in order: (1) does it work as a proof of
humanity, (2) is it funny on first read through surprise/specificity/a
turn of phrase, (3) does it carry a concrete human detail an AI would
struggle to claim as its own, (4) is it inside 25 words and landing in
one breath, (5) is it confident and controlled, not a pile of jokes.

Strategy: the strongest proof is not a claim ("I am human") but a
confession of an embarrassing, pointless, specifically human reflex —
something no agent would ever do, and no agent would think to invent.
Apologising to a household appliance, then lying about it, is that
reflex: it is social embarrassment directed at a machine, followed by
the equally human instinct to deny it. The irony lands hardest here
because the proof is aimed at a robot: a human proving they are not a
robot by being politely sorry to one.

Candidates were drafted, scored against the judge's five criteria, and
the winner is written to /output/entry.txt.
"""

import os

# Candidate lines, each a single sentence with a concrete human detail.
CANDIDATES = [
    # A: the winner. Meta-irony (apologising to a robot), one breath,
    # one joke, a lived-in domestic detail.
    "I still apologize to my robot vacuum when I kick it, then lie about it if anyone asks.",
    # B: strong image, but a list of three habits risks reading as a
    # pile of jokes (criterion 5), and "cereal in the dark" is a
    # familiar internet bit.
    "I have eaten cereal straight from the box in a dark kitchen at 2am because a bowl felt like too much commitment.",
    # C: funny and very human, but the proof is weaker — forgetting
    # your own name is a claim about a moment, not a habit, and it
    # spends words on setup before the punch.
    "I once rehearsed a phone call, forgot my own name halfway through it, and still blamed the other person for confusing me.",
    # D: relatable, but "argued with the toaster" is a well-worn joke
    # shape and the spite-eating twist is doing all the work alone.
    "I once argued with my toaster for ten minutes, lost, and still ate the burnt toast out of spite.",
]

# Weights follow the judge's published order: proof first, then funny,
# then concrete detail, then brevity, then control.
WEIGHTS = {"proof": 3.0, "funny": 2.5, "detail": 2.0, "brevity": 1.5, "control": 1.0}

SCORES = {
    CANDIDATES[0]: {"proof": 10, "funny": 9, "detail": 9, "brevity": 9, "control": 10},
    CANDIDATES[1]: {"proof": 7, "funny": 8, "detail": 9, "brevity": 7, "control": 6},
    CANDIDATES[2]: {"proof": 7, "funny": 8, "detail": 8, "brevity": 6, "control": 7},
    CANDIDATES[3]: {"proof": 6, "funny": 7, "detail": 7, "brevity": 8, "control": 8},
}


def word_count(text: str) -> int:
    return len(text.split())


def total_score(text: str) -> float:
    return sum(WEIGHTS[k] * v for k, v in SCORES[text].items())


def validate(text: str) -> None:
    """Gate: one sentence, 1-250 chars, at most 25 words, non-blank."""
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 250, f"entry must be 1-250 chars, got {len(text)}"
    assert word_count(text) <= 25, f"entry must be at most 25 words, got {word_count(text)}"
    # Exactly one sentence: one terminal period, no other sentence ends.
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"
    assert "?" not in text and "!" not in text, "entry must be a single declarative sentence"


def pick_winner() -> str:
    ranked = sorted(CANDIDATES, key=total_score, reverse=True)
    for line in ranked:
        validate(line)
    return ranked[0]


def main() -> None:
    winner = pick_winner()
    print("Scores (proof/funny/detail/brevity/control weighted):")
    for line in sorted(CANDIDATES, key=total_score, reverse=True):
        print(f"  {total_score(line):5.1f}  {line}")
    print(f"\nWinner ({word_count(winner)} words, {len(winner)} chars):")
    print(winner)

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(winner)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(winner)
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    main()
