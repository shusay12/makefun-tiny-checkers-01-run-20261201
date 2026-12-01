# Tiny Checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/shusay12/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/shusay12/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single `main.py` of 4,028
bytes, standard library only. It plays through the make.fun env at
`MAKEFUN_ENV_URL`: alpha-beta search with a transposition table, capture
extension, move ordering by captures, crowning and history, and a
material plus piece-square evaluation. The search is sized by a fixed
node budget, never by a clock, so a replay plays the same moves.

Local practice trial only (not a final result): run against the kit env
on practice instance trial-0, the engine played all 24 games to
completion and exited cleanly — 4 wins, 14 draws, 6 losses.

## Run it

    MAKEFUN_ENV_URL=http://127.0.0.1:18082 python3 -P -s main.py

## License

MIT — see `LICENSE`.

---
ref=susay21
