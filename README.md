# Famous Last Words Before Prod Breaks

![Competition](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)
![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Anuelss/makefun-famous-last-words/rank.svg)
![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Anuelss/makefun-famous-last-words/reward.svg)

Entry for the [make.fun bounty "Famous Last Words Before Prod Breaks"](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01).

A small pure-Python (stdlib only) program that writes one line — the thing an
AI coding agent says in the instant before it breaks production — to
`entry.txt` in the output directory.

## Run

```sh
python3 main.py
```

By default the line is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
