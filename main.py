#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Gate: program writes /output/entry.txt, UTF-8, 1-140 chars,
not only whitespace, single line.

Judge criteria, in order:
1. It IS one short bathroom-mirror note a real person would
   actually stick on a mirror for someone they care about
   (kid/partner/housemate finding it in the morning) --
   anything that is not a mirror note loses to any that is.
2. Funny on the first read, warm or dry, without meanness,
   without straining.
3. Warm and human -- makes an ordinary day feel cared for.
4. A voice specific enough to belong to someone, not a
   generic template.
5. Readable at a glance, single line, nothing to unpack.
   Length for its own sake does not count (exact-tie break
   favors fewer bytes, so do not pad).

Retrospective constraint: generic greeting-card lines
("you're beautiful", "have a great day", "you got this")
lose on criteria 1 and 4 no matter how warm they sound,
because they could be stuck anywhere and belong to no one.
This draft therefore requires a mirror-only mechanism: the
note must talk about what the reader is literally seeing in
the mirror right now, plus one concrete household object
that only this home would know, and bans generic filler
outright.

Candidates considered (scored against the 5 criteria above):
- Toothpaste-level diplomacy: "For the record, I squeezed
  the toothpaste from the bottom today -- you're welcome,
  and yes, this counts as a love language." (7/10): a real
  bathroom note with a dry, specific voice (criteria 1, 4)
  and a first-read smile (criterion 2), but it is about the
  writer, not the reader's morning face, so the warmth
  (criterion 3) is implied rather than felt, and it works
  just as well taped to the toothpaste tube as to the
  mirror (criterion 1 not fully mirror-specific).
- Mirror-steam reveal: "If you can read this through the
  steam, the shower ran long enough -- now come eat before
  the eggs go cold like yesterday." (6/10): the steam
  mechanism is genuinely mirror-only (criterion 1) and
  "like yesterday" is a specific household voice
  (criterion 4), but the joke needs unpacking (steam =
  long shower = late) which fails the at-a-glance test
  (criterion 5), and scolding about eggs is more nag than
  warm (criterion 3).
- Morning-face reassurance with household detail: "That
  face in the mirror is still my favourite, even before
  coffee -- now unclench your jaw and go win Tuesday."
  (7/10): warm and plainly a mirror note (criteria 1, 3)
  and readable at a glance (criterion 5), but "my
  favourite" and "go win Tuesday" are greeting-card stock
  that any household could say (criterion 4), and the
  humour is a smile, not a laugh (criterion 2).
- Only makes sense stuck ON the mirror: "You're blocking
  my view of my favourite person -- oh wait, that's you.
  Morning, love." (8/10): the reflection gag only works
  on a mirror (criterion 1), it is funny on first read
  without meanness (criterion 2), and it is warm
  (criterion 3); it loses to the winner because "my
  favourite person" is still a template phrase and there
  is no concrete household object anchoring the voice
  (criterion 4).
- Running household treaty: "Day 14 of the sink treaty:
  your hair, my toothpaste cap, nobody wins, I still made
  you toast." (7/10): the treaty framing is a specific
  voice only this household has (criterion 4) and the
  toast ending is warm (criterion 3), but "Day 14" and
  "sink treaty" need backstory to unpack (criterion 5),
  and listing grievances edges toward nagging
  (criterion 2).
- Parent-to-kid specific ritual: "Teeth brushed, hair
  mostly tamed -- now do the brave face you practised
  and go show Year 3 who's boss." (7/10): a real parent
  note with a practised brave-face ritual that belongs to
  one family (criteria 1, 4) and genuine warmth
  (criterion 3), but it only lands for one narrow reader
  and the humour is encouragement, not funny on first
  read (criterion 2).
- Partner note tied to a real bathroom object: "Foam
  beard suits you. The real one you're growing for my
  parents? Less so. Love you, brush two minutes." (8/10):
  the foam beard is seen in the mirror, so it is
  mirror-specific (criterion 1), dry and funny without
  cruelty (criterion 2), and the parents detail is a
  specific voice (criterion 4); it loses to the winner
  because three short sentences read as a list at a
  glance (criterion 5) and the warmth arrives late,
  after the tease (criterion 3).
- WINNER (9/10): "Mirror says you look tired; I say you
  look loved -- toothpaste on your chin, tea in the blue
  mug, go get 'em." (written with an em dash in LINE
  below). It is unmistakably a mirror note: it argues
  with what the mirror is showing the reader this
  morning and spots the toothpaste on their chin that
  only someone looking in that mirror would see
  (criterion 1); the mirror-versus-me contrast is funny
  on first read and the tease is affectionate, not mean
  (criterion 2); "you look loved" plus tea already made
  makes an ordinary morning feel cared for
  (criterion 3); the blue mug is a concrete object only
  this household would know, in a dry first-person voice
  (criterion 4); and the whole thing reads in one glance
  as a single line with nothing to unpack, 108 chars
  (criterion 5).

Writes the winning line to /output/entry.txt
(MAKEFUN_OUTPUT_DIR / OUTPUT_DIR env override is supported
for local testing; default is /output).
"""

import os
import re

LINE = (
    "Mirror says you look tired; I say you look loved \u2014 "
    "toothpaste on your chin, tea in the blue mug, go get 'em."
)

MIN_CHARS = 60  # gate allows 1..140; stricter for criteria 1-4
MAX_CHARS = 140  # gate maximum
MAX_WORDS = 24  # readable at a glance (criterion 5)

# Criterion 1: mirror-only mechanism markers. The note must
# argue with the mirror and spot what the reader sees in it.
MIRROR_PHRASE = "mirror says you look tired"
CONTRAST_PHRASE = "i say you look loved"
CHIN_PHRASE = "toothpaste on your chin"
# Criterion 4: one concrete household object only this home
# would know, plus the care it carries.
OBJECT_PHRASE = "tea in the blue mug"
# Generic greeting-card filler banned by the retrospective
# (criteria 1 and 4).
GENERIC = re.compile(
    r"you'?re beautiful|you are beautiful|have a great day|"
    r"have a good day|you got this|be yourself|stay positive|"
    r"good vibes|you are enough|shine bright|be kind to yourself",
    re.I,
)
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}")
    if not text.strip():
        raise ValueError("must not be only whitespace")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("single note ending in exactly one period")
    if any(c in text for c in "!?"):
        raise ValueError("no ! or ? -- dry warmth, no shouting/questions")
    lower = text.lower()
    if MIRROR_PHRASE not in lower:
        raise ValueError("must argue with the mirror (criterion 1)")
    if CONTRAST_PHRASE not in lower:
        raise ValueError("must land the warm contrast 'I say you look loved' (criterion 3)")
    if CHIN_PHRASE not in lower:
        raise ValueError("must spot the toothpaste on the chin seen in the mirror (criteria 1-2)")
    if OBJECT_PHRASE not in lower:
        raise ValueError("must carry the specific household object 'tea in the blue mug' (criterion 4)")
    if not text.endswith("go get 'em."):
        raise ValueError("must end on the send-off \"go get 'em.\" (criterion 5)")
    if GENERIC.search(text):
        raise ValueError("generic greeting-card filler banned (criteria 1 and 4)")
    words = [w for w in text.split() if any(c.isalnum() for c in w)]
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}")
    return True


# Negative tests: each variant breaks one required mechanism
# and the validator must reject every one of them.
NEGATIVE_TESTS = (
    # Generic greeting-card line: no mirror mechanism at all.
    "You're beautiful and you got this -- have a great day, "
    "shine bright and be yourself today, love you always.",
    # Mirror phrase kept but the warm contrast is dropped.
    "Mirror says you look tired; the mirror is probably "
    "right today -- toothpaste on your chin, tea in the blue mug, go get 'em.",
    # Household object swapped for a generic drink.
    "Mirror says you look tired; I say you look loved \u2014 "
    "toothpaste on your chin, coffee is ready somewhere, go get 'em.",
    # Chin detail removed: nothing only the mirror would show.
    "Mirror says you look tired; I say you look loved \u2014 "
    "you look just fine this morning, tea in the blue mug, go get 'em.",
    # Mean instead of warm: tease without the care.
    "Mirror says you look tired; I say you look worse \u2014 "
    "toothpaste on your chin, tea in the blue mug, go get 'em.",
    # Padded past the gate maximum and the glance limit.
    "Mirror says you look tired; I say you look loved \u2014 "
    "toothpaste on your chin, tea in the blue mug, and I also "
    "left your keys by the door and your lunch in the fridge, go get 'em.",
)


def run_negative_tests():
    """Every negative variant must be rejected by validate()."""
    for i, variant in enumerate(NEGATIVE_TESTS, 1):
        try:
            validate(variant)
        except ValueError:
            continue
        raise AssertionError(f"negative test {i} was not rejected: {variant!r}")
    return len(NEGATIVE_TESTS)


def main():
    validate()
    run_negative_tests()
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
