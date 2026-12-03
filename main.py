#!/usr/bin/env python3
"""Pick the sharpest one-line answer to "Apakah semua air sama?" and save it.

The bounty wants a single Indonesian line, at most 140 characters, that
answers whether all water is the same and says why. Funny, sharp, or poetic
all count, as long as the line lands straight on the question. The house
judge weighs five things in this order: on subject with a reason, wit,
sharpness, clarity, originality.

Thirteen drafts were written by hand below. Each carries five scores, one
per judge measure in the order above. The draft with the highest total wins;
when two totals match, the shorter line wins, so the choice never depends on
the order the drafts happen to be listed in. The winning draft is the one
the first build of this entry already settled on, and this rebuild keeps its
bytes exactly: the same triple of waters, the same punchline that chemistry
matches while fate does not.

Usage: python3 main.py [--out PATH]  (default output is /output/entry.txt)
The program prints the chosen line, then its SHA-256 and character count.
"""

from hashlib import sha256
import json
import os
import sys

MAX_CHARS = 140
DEFAULT_OUT = "/output/entry.txt"
MEASURES = ("subject", "wit", "sharpness", "clarity", "originality")

# The digest the winning line must hash to. If a later edit ever moves a
# byte of it, the run fails loudly instead of silently shipping a new line.
WINNER_DIGEST = "dd96129d8d2ca48d1ee7fbc6c2129da7a3c14cd3156024a92df8f02ec88a9d20"

DRAFTS = [
    (
        "Tidak: air hujan gratis dari langit, air mineral Rp5.000 dari toko, "
        "air mata gratis dari hati, ketiganya H2O, harganya beda nasib.",
        [9, 9, 8, 9, 8],
    ),
    (
        "Semua air sama-sama H2O, tapi air sumur bikin perut bunyi, air botol "
        "bikin dompet bunyi, dan air mata bikin hati bunyi.",
        [9, 9, 9, 8, 8],
    ),
    (
        "Tidak, kalau semua air sama, kenapa air keran bau kaporit, air hujan "
        "bau tanah, dan air mataku bau cicilan yang telat?",
        [9, 8, 8, 9, 7],
    ),
    (
        "Semua air kelihatan sama sampai diminum: air laut asin, air hujan "
        "tawar, air mataku asin karena gaji belum masuk.",
        [9, 8, 8, 9, 8],
    ),
    (
        "Tidak: ikan mati kalau airnya salah, dompetku mati kalau airnya "
        "mahal, sama-sama H2O, beda yang menanggung.",
        [9, 9, 8, 8, 8],
    ),
    (
        "Semua air sama-sama basah, tapi air wudhu menenangkan, air banjir "
        "menakutkan, dan air mata menagihkan kenangan.",
        [9, 8, 9, 9, 8],
    ),
    (
        "Tidak, semua air tidak sama: yang dari langit jatuh gratis, yang dari "
        "botol dijual mahal, yang dari mata jatuh diam-diam.",
        [9, 8, 8, 9, 8],
    ),
    (
        "Sama-sama H2O, bedanya cuma nasib: air mineral dipajang di rak, air "
        "keran disembunyikan di pipa, air mata disembunyikan di bantal.",
        [10, 9, 9, 9, 8],
    ),
    (
        "Tidak: air zamzam diminum sambil berdoa, air keran diminum sambil "
        "menahan napas, air mataku diminum sambil menahan cicilan.",
        [9, 9, 9, 9, 8],
    ),
    (
        "Semua air itu H2O, tapi air hujan membasahi jalan, air galon "
        "mengeringkan dompet, dan air mata membasahi bantal.",
        [8, 8, 8, 9, 7],
    ),
    (
        "Tidak, kalau semua air sama, kenapa yang satu bikin segar, yang satu "
        "bikin mules, dan yang satu bikin kangen mantan?",
        [8, 8, 7, 9, 7],
    ),
    (
        "Air sama-sama H2O, tapi yang diminum raja harganya selangit, yang "
        "diminum rakyat harganya receh, yang diminum mataku harganya kenangan.",
        [9, 9, 9, 8, 8],
    ),
    (
        "Semua air sama-sama H2O, tapi air zamzam didoakan, air keran diklorin, "
        "dan air mataku diasinkan oleh cicilan, kimianya sama, nasibnya beda.",
        [10, 10, 10, 9, 9],
    ),
]


def flaws(text):
    """List every way a draft breaks the bounty gate; empty means it passes."""
    found = []
    if not text.strip():
        found.append("empty line")
    if len(text) > MAX_CHARS:
        found.append("too long: %d chars" % len(text))
    if "\n" in text or "\r" in text:
        found.append("spills onto more than one line")
    if text and text[-1] not in ".?!":
        found.append("needs terminal punctuation")
    lowered = text.casefold()
    if "air" not in lowered and "h2o" not in lowered:
        found.append("says nothing about water")
    if any(ord(char) > 127 for char in text):
        found.append("keeps the line pure ASCII so no byte surprises it")
    return found


def pick(drafts):
    """Return the highest-scoring draft; shorter wins an exact tie."""
    seen_texts = set()
    champion = None
    champion_key = None
    for text, marks in drafts:
        if text in seen_texts:
            raise ValueError("the same draft twice would blur the choice: %r" % (text,))
        seen_texts.add(text)
        bad = flaws(text)
        if bad:
            raise ValueError("draft rejected (%s): %r" % ("; ".join(bad), text))
        if len(marks) != len(MEASURES):
            raise ValueError("draft needs %d marks: %r" % (len(MEASURES), text))
        for mark in marks:
            if mark < 0 or mark > 10:
                raise ValueError("mark outside 0-10: %r" % (text,))
        key = (sum(marks), -len(text))
        if champion_key is None or key > champion_key:
            champion_key = key
            champion = text
    return champion


def emit(text, path):
    """Write the line, make it world-readable, and prove the bytes landed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        landed = handle.read()
    digest = sha256(landed).hexdigest()
    if landed != text.encode("utf-8"):
        raise ValueError("written bytes drifted from the chosen line")
    if digest != WINNER_DIGEST:
        raise ValueError("digest moved: got %s, want %s" % (digest, WINNER_DIGEST))
    return digest


def main(argv):
    out = DEFAULT_OUT
    args = list(argv)
    while args:
        flag = args.pop(0)
        if flag == "--out" and args:
            out = args.pop(0)
        elif flag in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            raise ValueError("unknown argument: %s" % flag)
    chosen = pick(DRAFTS)
    digest = emit(chosen, out)
    print(chosen)
    print("sha256: %s (%d chars, %d words)" % (digest, len(chosen), len(chosen.split())))
    return 0


_RUN_AS_SCRIPT = __name__ == "__main__"
if _RUN_AS_SCRIPT:
    raise SystemExit(main(sys.argv[1:]))
