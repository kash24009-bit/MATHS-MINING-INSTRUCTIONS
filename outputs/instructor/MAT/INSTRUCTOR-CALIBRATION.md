# Instructor calibration · Mathematics (041) · vault batch B06 · board years 2023, 2024, 2025, 2026 · years closed: 2023 · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2025, 2026): frac 1, last 0, sqp 0, spread 0.5, fam 0.5
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 79 | 22% | 2% |
| 2 | 80 | 24% | 2% |
| 3 | 79 | 23% | 3% |
| 4 | 80 | 35% | 3% |
| 5 | 80 | 31% | 3% |
| 6 | 79 | 39% | 7% |
| 7 | 80 | 57% | 9% |
| 8 | 79 | 58% | 10% |
| 9 | 80 | 75% | 14% |
| 10 | 80 | 90% | 32% |

Return groups: 1 (together 2% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2025:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 244 | 67% | 71% |
| kit default score | 142 | 57% | 57% |
| random x100 (mean) | 142 | 32% | 57% |

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 277 | 78% | 84% |
| kit default score | 176 | 72% | 72% |
| random x100 (mean) | 176 | 37% | 72% |

Patterns - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2025:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 78 | 96% | 96% |
| kit default score | 34 | 67% | 67% |
| random x100 (mean) | 34 | 39% | 67% |

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 87 | 99% | 99% |
| kit default score | 36 | 70% | 70% |
| random x100 (mean) | 36 | 41% | 70% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2025 | pattern | 1 of 2 years | 73/212 = 34% |
| 2025 | pattern | 2 of 2 years | 103/144 = 72% |
| 2025 | family | 1 of 2 years | 11/12 = 92% |
| 2025 | family | 2 of 2 years | 70/73 = 96% |
| 2026 | pattern | 1 of 3 years | 47/214 = 22% |
| 2026 | pattern | 2 of 3 years | 56/115 = 49% |
| 2026 | pattern | 3 of 3 years | 83/111 = 75% |
| 2026 | family | 1 of 3 years | 0/5 = 0% |
| 2026 | family | 2 of 3 years | 6/12 = 50% |
| 2026 | family | 3 of 3 years | 67/72 = 93% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2025 | 1 yrs | 35/100 = 35% | 38/112 = 34% |
| 2025 | 2 yrs | 103/144 = 72% | - |
| 2026 | 1 yrs | 24/84 = 29% | 23/130 = 18% |
| 2026 | 2 yrs | 42/82 = 51% | 14/33 = 42% |
| 2026 | 3 yrs | 83/111 = 75% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2025 | 0 | - | 0 | - |
| 2026 | 0 | - | 0 | - |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2025 | 2024 | 67% | 96% |
| 2025 | 2023+2024 | 81% | 99% |
| 2026 | 2025 | 78% | 99% |
| 2026 | 2024+2025 | 89% | 99% |
| 2026 | 2023+2024+2025 | 91% | 99% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2025 | 20% | 71 | 44% |
| 2025 | 40% | 142 | 57% |
| 2025 | 60% | 214 | 68% |
| 2025 | 80% | 285 | 75% |
| 2025 | 100% | 356 | 81% |
| 2026 | 20% | 88 | 50% |
| 2026 | 40% | 176 | 72% |
| 2026 | 60% | 264 | 84% |
| 2026 | 80% | 352 | 87% |
| 2026 | 100% | 440 | 91% |
