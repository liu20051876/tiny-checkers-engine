# tiny-checkers-engine

Strongest checkers engine in 4KB of Python — make.fun tiny-checkers-01-run-20261201 entry.

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/liu20051876/tiny-checkers-engine/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/liu20051876/tiny-checkers-engine/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

`main.py` (at most 4,096 bytes, Python 3.13 standard library only) plays 8x8 English draughts (OpenSpiel rules) against the house ladder through the env at `MAKEFUN_ENV_URL`: negamax with alpha-beta, a transposition table and capture quiescence, under a fixed node budget per move — deterministic, no clock, no model calls.

- Engine: `main.py`
- License: MIT
