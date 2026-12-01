# Tiny Checkers — 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Ardikhj/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Ardikhj/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in at most 4,096 bytes of Python
(`main.py`, standard library only). It talks to the house env and plays
the ladder: negamax alpha-beta with a transposition table, principal
variation search, killer moves, capture quiescence, and iterative
deepening to a fixed node budget per move (never a clock, so replays
play the same moves). Evaluation is material (man 100, king 300) plus
piece-square terms for advancement, back-rank guard, and centralisation.
Entry for the make.fun bounty
"The strongest checkers engine in 4 KB of Python, 1 December 2026".
