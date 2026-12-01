# Checkers Edge

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/h2tran/mf-checkers-engine/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/h2tran/mf-checkers-engine/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in 4,096 bytes of Python, entered in
the make.fun tiny checkers engine bounty.

`main.py` is the whole engine: bitboard move generation with compulsory
captures and multi-jumps, negamax alpha-beta with iterative deepening under a
fixed node budget, a transposition table, and a material + piece-square
evaluation with a trade bonus. It plays the house ladder through the env at
`MAKEFUN_ENV_URL`, searching to a fixed number of nodes per move — never a
clock — so every trial replays deterministically.

## Layout

- `main.py` — the engine (at most 4,096 bytes)
- `LICENSE` — MIT

MIT licensed.
