# Instructor calibration · Mathematics (041) · vault batch B05 · board years 2024, 2025, 2026 · years closed: none · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2026): frac 2, last 0.5, sqp 0, spread 2, fam 2
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 37 | 22% | 4% |
| 2 | 37 | 22% | 5% |
| 3 | 37 | 24% | 2% |
| 4 | 37 | 35% | 4% |
| 5 | 38 | 32% | 3% |
| 6 | 37 | 59% | 8% |
| 7 | 37 | 65% | 10% |
| 8 | 37 | 54% | 7% |
| 9 | 37 | 70% | 15% |
| 10 | 38 | 84% | 31% |

Return groups: 1 (together 4% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 277 | 78% | 79% |
| kit default score | 149 | 63% | 63% |
| random x100 (mean) | 149 | 34% | 63% |

Patterns - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 87 | 99% | 99% |
| kit default score | 35 | 69% | 69% |
| random x100 (mean) | 35 | 39% | 69% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2026 | pattern | 1 of 2 years | 73/225 = 32% |
| 2026 | pattern | 2 of 2 years | 101/147 = 69% |
| 2026 | family | 1 of 2 years | 4/11 = 36% |
| 2026 | family | 2 of 2 years | 69/77 = 90% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2026 | 1 yrs | 48/130 = 37% | 25/95 = 26% |
| 2026 | 2 yrs | 101/147 = 69% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2026 | 0 | - | 0 | - |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2026 | 2025 | 78% | 99% |
| 2026 | 2024+2025 | 89% | 99% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2026 | 20% | 74 | 46% |
| 2026 | 40% | 149 | 63% |
| 2026 | 60% | 223 | 74% |
| 2026 | 80% | 298 | 80% |
| 2026 | 100% | 372 | 89% |
