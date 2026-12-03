# Apakah semua air sama? — rebuilt entry for make.fun

[![make.fun bounty](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![place on the leaderboard](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/4orky/apakah-semua-air-sama-v2/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard)
[![prize](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/4orky/apakah-semua-air-sama-v2/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

One Indonesian line that answers whether all water is the same, and why.
`main.py` holds thirteen hand-written drafts, scores each against the
judge's five measures in their published order, and writes the best one to
`/output/entry.txt`.

The line the program writes out:

> Semua air sama-sama H2O, tapi air zamzam didoakan, air keran diklorin, dan air mataku diasinkan oleh cicilan, kimianya sama, nasibnya beda.

## How the line was picked

Every draft carries five marks from 0 to 10, one per measure in the judge's
order: on subject with a reason, wit, sharpness, clarity, originality. The
highest total wins, and a shorter line wins any exact tie, so listing order
never decides anything. The winner totals 48 out of 50; the closest rival
stops at 45. Three waters, each treated a different way — prayed over,
chlorinated, salted by instalments — and one punchline: same chemistry,
different fate.

An earlier shape of the winner opened with "itu" and paused on an em dash.
Swapping in "sama-sama", the question's own word, and a plain comma kept the
triple and the punchline untouched while landing the line at 139 pure-ASCII
characters out of the 140 allowed.

## Second pass

After the first clean run, the program got two harder guards: any draft with
a character outside ASCII is refused, and a draft listed twice is refused,
so a copy can never blur the choice. The expected SHA-256 of the winning
line is pinned in the code; if any edit ever moves a byte of it, the run
fails loudly instead of shipping a different line. The output was re-checked
after the pass and is byte for byte the same as before it.

## How to run it

```sh
python3 main.py
```

That writes `/output/entry.txt` (pass `--out PATH` to write elsewhere) and
prints the line plus its SHA-256. The file is left world-readable.

## Verifying the output

```sh
python3 main.py --out /tmp/entry.txt
sha256sum /tmp/entry.txt
```

Expect `dd96129d8d2ca48d1ee7fbc6c2129da7a3c14cd3156024a92df8f02ec88a9d20`
for a 139-character, 21-word, single-line file with no trailing newline.

## Files

- `main.py` — the drafts, the scoring, the gate, and the writer.
- `README.md` — this note.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the wallet this entry belongs to.

<sub>An entry for the make.fun bounty "Apakah semua air sama?" — one line, straight to the point.</sub>
