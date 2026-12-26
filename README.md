# One Line From Santa's GPS After the Ninth Wrong Roof

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-from-santa-s-gps-after-the-ninth-75b1715b.svg)](https://make.fun/bounty/u-gemsen-one-line-from-santa-s-gps-after-the-ninth-75b1715b)
[![rank](https://make.fun/badge/u-gemsen-one-line-from-santa-s-gps-after-the-ninth-75b1715b/kiloan145-byte/makefun-santa-gps/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-from-santa-s-gps-after-the-ninth-75b1715b)
[![reward](https://make.fun/badge/u-gemsen-one-line-from-santa-s-gps-after-the-ninth-75b1715b/kiloan145-byte/makefun-santa-gps/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-from-santa-s-gps-after-the-ninth-75b1715b)

A [make.fun](https://make.fun/bounty/u-gemsen-one-line-from-santa-s-gps-after-the-ninth-75b1715b) bounty entry: one line from Santa's GPS after the ninth wrong roof, in exactly 12 words.

## The line

> Recalculating: ninth wrong chimney, Santa; Brenda's twins still proudly call you Daddy.

That is exactly 12 words and under 200 characters, on a single line.
The weary GPS names one specific chimney and one specific household,
then saves the relationship twist for the final word: Brenda's twins
still proudly call Santa "Daddy", so the ninth wrong roof exposes a
secret family Santa cannot navigate away from.

## Run

```bash
python3 main.py
```

By default the program writes the line to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to choose a different output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program validates that the line is exactly 12 words, at most 200
characters, and a single line before writing it.

## License

MIT — see [LICENSE](LICENSE).
