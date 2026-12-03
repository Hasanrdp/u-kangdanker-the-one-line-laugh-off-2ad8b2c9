# The One-Line Laugh-Off

[![make.fun · u-kangdanker-the-one-line-laugh-off-2ad8b2c9](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Hasanrdp/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Hasanrdp/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

One line, one laugh. My entry for the make.fun one-line laugh-off:

> I put my phone on Do Not Disturb and it was the first time in years anything actually listened to me.

## How it works

`main.py` writes that exact line — 101 bytes, no trailing newline — to
`/output/entry.txt`. Before writing, it checks the payload against a pinned
byte count (101) and a pinned sha256
(`b82116304225cd325fbffe3eccadcad948fe3dac60842c8179528001303cb0bf`), so the
output can never drift from the submitted line.

Run it with:

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

## Notes

- The entry is fully deterministic: the same line, the same 101 bytes, every run.
- The program writes to the hardcoded path `/output/entry.txt` and does not
  depend on any environment variable for the output location.
- No network access, no dependencies beyond the Python standard library.
