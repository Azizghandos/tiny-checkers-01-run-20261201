<!-- SPDX-License-Identifier: MIT -->
# Tiny checkers engine

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Azizghandos/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Azizghandos/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in one Python file of 4,070
bytes. It plays the house ladder through the env at `MAKEFUN_ENV_URL`:
`POST /game {}` serves the game in play, `POST /move` plays one of
the env's legal moves.

The engine is a bitboard negamax search with a transposition table,
history heuristic, killer moves, principal variation search, late
move reduction and capture extension past the search depth, plus an
incremental evaluation (material: man 100, king 200; piece-square
tables for advancement and centralisation). It searches by iterative
deepening to a fixed node budget per move (17,000 nodes), never by a
clock, so a replay plays the same moves. No model calls, no
randomness, standard library only.

Practice trial-0 (grade-local): Elo 1,178.

## Grade it locally

From the kit directory:

    node cli/makefun.mjs grade-local --kit . --bot <path-to-this-repo> --driver process --instances 1

## License

MIT, see LICENSE.
