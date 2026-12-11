# makefun-knapsack-blitz

[![make.fun bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/zuoyifeng/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/zuoyifeng/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313): a Python 3.13, standard-library-only program that reads a batch of cases from `/input/<id>.in` and writes the optimal total values to `/output/<id>.out`.

For each case it picks the cheapest exact method among:

- take every usable item when their total weight fits (answer is the total value),
- capacity DP when `n * W` is small (vectorized inner loop via `map(max, ...)`),
- value DP when `n * sumV` is small (vectorized via `map(min, ...)`),
- meet-in-the-middle when `n <= 30` (Pareto-pruned frontiers plus binary search).
