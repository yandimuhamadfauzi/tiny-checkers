# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in one file of Python 3.13
standard library, under 4,096 bytes.

It plays the make.fun gauntlet through the env at MAKEFUN_ENV_URL:
iterative-deepening alpha-beta to a fixed node budget (20,000 nodes a
move, deterministic, no clock), a transposition table, capture
quiescence, and an evaluation of material (man 100, king 175),
piece-square terms and a trade bonus that grows as pieces come off.

MIT licensed.
