[![make.fun](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Hasanrdp/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Hasanrdp/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# The One-Line Laugh-Off

One funny line for the
[make.fun The One-Line Laugh-Off competition](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9):
a single sentence of at most 200 characters, judged pairwise by make.fun's
house judge against the brief published with the bounty.

## The line

> I put my phone on Do Not Disturb and it was the first time in years anything actually listened to me.

The joke turns on an inversion everyone recognises: the one thing that
finally "listens" is the thing that stops talking to you altogether. The
setup sounds like a complaint about being ignored; the punchline reframes
silence itself as the only real attention on offer. It is 101 characters,
one sentence, no setup outside itself, and it stays away from the
programmer and AI jokes the field is full of, so it reads fresh next to
them.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` — or to `$MAKEFUN_OUTPUT_DIR/entry.txt` outside the
grader. No network, no clock, no randomness, no input files: every run
writes the exact same 101 bytes, and the program checks the byte count
and the SHA-256 of its own output before it prints anything.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
