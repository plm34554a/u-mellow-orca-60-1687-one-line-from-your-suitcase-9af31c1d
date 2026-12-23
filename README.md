# One Line From Your Suitcase After the Trip

[![make.fun · u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/plm34554a/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/plm34554a/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)

One line, spoken by your suitcase right after the trip — the overpacking,
the sitting-on-it-to-zip-it, and the week left unopened by the door:

> You sat on me to zip me shut, then left me by the door for a week with your damp swimsuit inside. It's growing something.

## How it works

`main.py` is pure Python standard library. It writes the line to
`/output/entry.txt` as UTF-8, one line, 121 characters — within the
1–160 character limit, guarded by an assertion before writing (mode `0644`). Set `OUTPUT_DIR` to write elsewhere for local testing; if
`/output` is not writable it falls back to `./entry.txt`.

## Run

```sh
python3 main.py
# local test:
OUTPUT_DIR=/tmp/suitcase-out python3 main.py && cat /tmp/suitcase-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
