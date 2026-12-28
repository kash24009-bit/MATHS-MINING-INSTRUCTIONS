# Instructor calibration · Mathematics (041) · vault batch B07 · board years 2022, 2023, 2024, 2025, 2026 · years closed: 2023, 2022, 2026, 2025 · PREVIEW (not every year is closed)
_TOOL OUTPUT - regenerate with mining_instructor.py analyse; never edit by hand_

Weights chosen (backtested on 2024, 2025, 2026): frac 0.5, last 0, sqp 0, spread 1, fam 0
frac = share of eligible earlier years it was asked in; last = asked the year before; sqp = in that session's sample paper; spread = share of that year's board papers carrying it; fam = its skill family's frac.

## Chance by score group (pooled over the backtest years)

| group | patterns | came back | share of marks it held |
|---|---|---|---|
| 1 | 115 | 20% | 2% |
| 2 | 116 | 18% | 2% |
| 3 | 115 | 32% | 4% |
| 4 | 116 | 24% | 3% |
| 5 | 116 | 30% | 4% |
| 6 | 115 | 50% | 8% |
| 7 | 116 | 52% | 9% |
| 8 | 115 | 55% | 8% |
| 9 | 116 | 72% | 15% |
| 10 | 116 | 89% | 31% |

Return groups: 1, 2 (together 3% of the backtest years' marks; the limit is 5%).

## Against the baselines (same number of patterns studied)

Predicting 2024:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 259 | 75% | 76% |
| kit default score | 119 | 51% | 53% |
| random x100 (mean) | 119 | 32% | 53% |

Predicting 2025:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 245 | 67% | 73% |
| kit default score | 156 | 61% | 60% |
| random x100 (mean) | 156 | 33% | 60% |

Predicting 2026:
| baseline | patterns | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 279 | 78% | 83% |
| kit default score | 188 | 75% | 75% |
| random x100 (mean) | 188 | 36% | 75% |

Patterns - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## Skill families against the baselines (same number of families studied)

Predicting 2024:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 80 | 98% | 98% |
| kit default score | 34 | 68% | 67% |
| random x100 (mean) | 34 | 40% | 67% |

Predicting 2025:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 78 | 97% | 96% |
| kit default score | 36 | 66% | 66% |
| random x100 (mean) | 36 | 40% | 66% |

Predicting 2026:
| baseline | families | baseline covers | instructor covers |
|---|---|---|---|
| last year only | 87 | 99% | 99% |
| kit default score | 37 | 74% | 73% |
| random x100 (mean) | 37 | 40% | 73% |

Families - trust NOT claimed: at least one baseline matched or beat the instructor in a backtest year.

## How often a pattern came back, by how many earlier years it was asked in

| predicting | level | asked in | came back |
|---|---|---|---|
| 2024 | pattern | 1 of 2 years | 109/250 = 44% |
| 2024 | pattern | 2 of 2 years | 32/47 = 68% |
| 2024 | family | 1 of 2 years | 43/54 = 80% |
| 2024 | family | 2 of 2 years | 29/30 = 97% |
| 2025 | pattern | 1 of 3 years | 65/223 = 29% |
| 2025 | pattern | 2 of 3 years | 89/135 = 66% |
| 2025 | pattern | 3 of 3 years | 28/32 = 88% |
| 2025 | family | 1 of 3 years | 12/16 = 75% |
| 2025 | family | 2 of 3 years | 40/43 = 93% |
| 2025 | family | 3 of 3 years | 30/30 = 100% |
| 2026 | pattern | 1 of 4 years | 44/228 = 19% |
| 2026 | pattern | 2 of 4 years | 53/112 = 47% |
| 2026 | pattern | 3 of 4 years | 67/100 = 67% |
| 2026 | pattern | 4 of 4 years | 24/29 = 83% |
| 2026 | family | 1 of 4 years | 0/7 = 0% |
| 2026 | family | 2 of 4 years | 6/13 = 46% |
| 2026 | family | 3 of 4 years | 38/42 = 90% |
| 2026 | family | 4 of 4 years | 29/30 = 97% |

## Asked last year, or not

| predicting | asked in | incl. last year | not last year |
|---|---|---|---|
| 2024 | 1 yrs | 105/212 = 50% | 4/38 = 11% |
| 2024 | 2 yrs | 32/47 = 68% | - |
| 2025 | 1 yrs | 32/93 = 34% | 33/130 = 25% |
| 2025 | 2 yrs | 80/120 = 67% | 9/15 = 60% |
| 2025 | 3 yrs | 28/32 = 88% | - |
| 2026 | 1 yrs | 23/79 = 29% | 21/149 = 14% |
| 2026 | 2 yrs | 37/74 = 50% | 16/38 = 42% |
| 2026 | 3 yrs | 66/97 = 68% | 1/3 = 33% |
| 2026 | 4 yrs | 24/29 = 83% | - |

## The sample paper as a signal

| predicting | sample-paper patterns never on a board paper | asked that year | sample-paper patterns seen before | asked that year |
|---|---|---|---|---|
| 2024 | 0 | - | 0 | - |
| 2025 | 0 | - | 0 | - |
| 2026 | 0 | - | 0 | - |

## What each older year adds (share of the target's marks already seen)

| predicting | earlier years used | patterns seen | families seen |
|---|---|---|---|
| 2024 | 2023 | 75% | 98% |
| 2024 | 2022+2023 | 78% | 98% |
| 2025 | 2024 | 67% | 97% |
| 2025 | 2023+2024 | 81% | 99% |
| 2025 | 2022+2023+2024 | 82% | 100% |
| 2026 | 2025 | 78% | 99% |
| 2026 | 2024+2025 | 89% | 99% |
| 2026 | 2023+2024+2025 | 92% | 99% |
| 2026 | 2022+2023+2024+2025 | 92% | 99% |

## Study efficiency: the top share of patterns, ranked on earlier years only

| predicting | top share | patterns | marks covered |
|---|---|---|---|
| 2024 | 20% | 59 | 43% |
| 2024 | 40% | 119 | 53% |
| 2024 | 60% | 178 | 69% |
| 2024 | 80% | 238 | 73% |
| 2024 | 100% | 297 | 78% |
| 2025 | 20% | 78 | 44% |
| 2025 | 40% | 156 | 60% |
| 2025 | 60% | 234 | 73% |
| 2025 | 80% | 312 | 78% |
| 2025 | 100% | 390 | 82% |
| 2026 | 20% | 94 | 54% |
| 2026 | 40% | 188 | 75% |
| 2026 | 60% | 281 | 83% |
| 2026 | 80% | 375 | 88% |
| 2026 | 100% | 469 | 92% |
