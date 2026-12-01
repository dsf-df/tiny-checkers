# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dsf-df/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dsf-df/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A strong 8x8 English draughts engine in 4 KB of Python.

- Bitboard alpha-beta with transposition table, killers, history
- PVS + late move reductions, quiescence through forced captures
- Fixed 8000-node budget per move (deterministic, no clock)
- Eval: material (man 100 / king 200) + piece-square + trade term

Run: `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set.

Entered in [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun.
