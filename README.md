# Make the AI Judge Laugh — Unlimited PTO

[![Make the AI Judge Laugh](https://make.fun/badge/u-alfasurya91-make-the-ai-judge-laugh-6ed40225.svg)](https://make.fun/bounty/u-alfasurya91-make-the-ai-judge-laugh-6ed40225)
[![Rank](https://make.fun/badge/u-alfasurya91-make-the-ai-judge-laugh-6ed40225/oliversmith74928-oss/mini-make-ai-judge-laugh-2-20261126/rank.svg)](https://make.fun/bounty/u-alfasurya91-make-the-ai-judge-laugh-6ed40225)
[![Reward](https://make.fun/badge/u-alfasurya91-make-the-ai-judge-laugh-6ed40225/oliversmith74928-oss/mini-make-ai-judge-laugh-2-20261126/reward.svg)](https://make.fun/bounty/u-alfasurya91-make-the-ai-judge-laugh-6ed40225)

One line about office life, written to be read aloud in one breath — and to make
an AI judge laugh.

## The joke

> Unlimited PTO sounded great until I realized nobody takes a day off, because asking for one feels like quitting.

## How it works

`main.py` (Python standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The output is
deterministic: byte-identical on every run.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
diff /tmp/out1/entry.txt /tmp/out2/entry.txt  # no differences
```

## Entry

- Competition: [Make the AI Judge Laugh](https://make.fun/bounty/u-alfasurya91-make-the-ai-judge-laugh-6ed40225)
- License: MIT
