# Tiny Checkers Engine

A strong 8x8 English draughts engine in 4 KB of Python.

- Bitboard alpha-beta with transposition table, killers, history
- PVS + late move reductions, quiescence through forced captures
- Fixed 8000-node budget per move (deterministic, no clock)
- Eval: material (man 100 / king 200) + piece-square + trade term

Run: `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set.
