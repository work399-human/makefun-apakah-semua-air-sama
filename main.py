#!/usr/bin/env python3
"""make.fun entry: Apakah semua air sama?

Pure Python 3 standard library. No input, no network, no randomness.
Writes one line -- a witty Indonesian one-line answer to whether all
water is the same, and why -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

The line must pass the competition gate: UTF-8 text, 1 to 140
characters, not only whitespace, a single line.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Draft answers, written in this session. Each is one line in
# Indonesian answering "Apakah semua air sama?" with a reason.
CANDIDATES = [
    # v1: same water, different vessel -- the crystal glass costs
    # Rp50 ribu, the dipper is free; the snob is the container.
    "Tidak sama: air yang sama, dari gelas kristal harganya Rp50 ribu, dari gayung gratis \u2014 H\u2082O-nya sama, wadahnya yang sombong.",
    # v2: same H2O, different fate -- class framing.
    "Tidak \u2014 H\u2082O-nya sama, nasibnya beda: diminum orang kaya jadi 'mineral premium', diminum orang miskin jadi 'air keran'.",
    # v3: rain falls free, bottled water is billed -- who dares charge.
    "Tidak: air hujan jatuh gratis dari langit, air galon dibayar mahal \u2014 sama-sama H\u2082O, bedanya cuma siapa yang berani menagihnya.",
    # v4: tears are saltier than mineral water -- poetic, one drunk,
    # one wept.
    "Tidak \u2014 air mata lebih asin dari air mineral: sama-sama H\u2082O, bedanya yang satu diminum, yang satu ditangisi.",
    # v5: same H2O, one sold by the bottle, one flows free -- muddled
    # ending, kept as a negative control.
    "Tidak sama: H\u2082O-nya sama, tapi yang satu dijual Rp10 ribu sebotol dan yang satu mengalir gratis \u2014 yang haus tenggorokan, bukan dompet.",
    # v6: zamzam is priceless, tap water just passes the meter --
    # sharp for an Indonesian reader, but the syntax drags.
    "Tidak: kalau semua air sama, kenapa air zamzam tak ternilai sementara air keran cuma numpang lewat di meteran?",
]


MAX_CHARS = 140


def passes_gate(line):
    """The sealed gate: 1-140 chars, UTF-8, not only whitespace, one line."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")  # raises if not encodable
    return True


def score(line):
    """Deterministic rubric, in the judge's own order.

    On subject first: the line must answer "tidak sama" and give a
    reason -- it says the water is the same H2O yet differs somehow
    (+3 for opening with "Tidak", +2 for stating sameness and
    difference in one breath). Then wit: a punch twist at the end
    (+3 for "sombong" or "menagihnya", +2 for "ditangisi"). Then
    sharpness: a crisp price or fate contrast (+2). Then clarity:
    a tight line under the cap (+1 at 125 chars or fewer). Then
    originality: an unusual image instead of the plain tap-vs-bottle
    framing (+1 for "gayung", "langit", "air mata" or "zamzam").
    """
    points = 0
    if line.startswith("Tidak"):
        points += 3
    if line.count("sama") >= 2:
        points += 2
    if "sombong" in line or "menagihnya" in line:
        points += 3
    elif "ditangisi" in line:
        points += 2
    if "Rp" in line or "nasibnya beda" in line:
        points += 2
    if len(line) <= 125:
        points += 1
    if any(w in line for w in ("gayung", "langit", "air mata", "zamzam")):
        points += 1
    return points


def pick(candidates):
    """Pick the highest-scoring candidate that passes the gate.

    Ties break toward the shorter line, so the punch stays tight.
    """
    valid = [c for c in candidates if passes_gate(c)]
    if not valid:
        raise ValueError("no candidate passes the 140-char gate")
    return max(valid, key=lambda c: (score(c), -len(c)))


# The final line, chosen by the rubric above.
LINE = pick(CANDIDATES)


def main():
    """Write the chosen line to entry.txt."""
    if not passes_gate(LINE):
        raise ValueError("chosen line fails the 140-char gate")
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
