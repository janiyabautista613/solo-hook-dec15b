# Solo Hook — Make Solo Builders Click

![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)
![Python](https://img.shields.io/badge/python-3.13-green)
![License: MIT](https://img.shields.io/badge/license-MIT-yellow)

Entry for the make.fun bounty **"One-Line Hook: Make Solo Builders Click"**
(`u-crisp-koala-75-5645-one-line-hook-make-solo-fe4fcc69`).

`main.py` writes a single line (at most 120 characters) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`): a hook aimed
at a solo builder, swapping the payoff they already chase (likes) for a
concrete one tonight — one tiny program, a public ranking, and real money
for winning an AI bounty.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

## Test

```sh
python3 test_main.py
```

MIT licensed.
