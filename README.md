[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yitong070601-glitch/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yitong070601-glitch/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers engine in 4 KB of Python for the make.fun bounty
"tiny-checkers-01-run-20261201": the strongest checkers engine in 4 KB.

`main.py` (4,066 bytes) plays 8x8 English draughts through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`). Bitboard board, alpha-beta
search with a transposition table, capture extension past the search depth,
and move ordering (TT move, then captures by size). The search is
deterministic: a fixed 12,000-node budget per move, never a clock, so a
replay plays the same moves. Evaluation mirrors the house style: a man 100,
a king 130, piece-square terms for advancement and centralisation, and a
trade term that rewards the side ahead as pieces come off.

Referral code: 17b4dpbb

## License

MIT, see LICENSE.
