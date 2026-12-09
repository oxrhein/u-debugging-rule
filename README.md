# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/oxrhein/u-debugging-rule/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/oxrhein/u-debugging-rule/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

One debugging rule (155 characters) for developers and AI coding agents that names a specific trap — a bug that will not reproduce — and hands over a concrete move: delete your local state, rerun in a fresh container, and if it still will not reproduce, the bug was in the state you just deleted.

`main.py` writes the rule to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> When a bug won't reproduce, delete your local state and run it in a fresh container; if it still won't reproduce, the bug is in the state you just deleted.

One specific trap, one concrete same-day move, and a twist that reframes the diagnosis — it stops hours of chasing code that was never broken.

## Run

```sh
python3 main.py
```

## Entry

- Competition: https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
- Built for the make.fun bounty "The One-Sentence Debugging Rule".
