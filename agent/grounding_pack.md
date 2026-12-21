# Grounding Pack

The assistant must treat the facts below as true. The data is synthetic (four weeks, 5 October to 1 November 2026, Mumbai and Bengaluru). On time means delivery in 10 minutes or less.

## Grounding data

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Clean orders after removing 60 duplicates and 266 blank delivery times | 8734 | outputs/part_a_results.txt (rows_clean) |
| 2 | On-time rate (delivery_min <= 10) | 77.9025% | outputs/part_a_results.txt (on_time_pct) |
| 3 | Strict on-time rate (delivery_min < 10) | 65.0905% | outputs/part_a_results.txt (on_time_pct_strict) |
| 4 | Mean and median delivery time | 8.7362 and 9.0000 minutes | outputs/part_a_results.txt |
| 5 | Worst cell: Andheri (Evening) | 8.2627% on time (472 orders) | outputs/part_b_results.txt, outputs/part_b_cell_table.csv |
| 6 | Second-worst cell: Koramangala (Evening) | 30.5785% on time (484 orders) | outputs/part_b_results.txt, outputs/part_b_cell_table.csv |
| 7 | Third-worst cell: Whitefield (Lunch) | 51.4986% on time (367 orders); the fourth-lowest cell, Powai (Evening), is at 70.1717% | outputs/part_b_results.txt |
| 8 | Lowest band, category and cluster (Evening) 54.2256%; Fruits & Vegetables 62.8239%; Andheri 64.9351% | outputs/part_b_results.txt |
| 9 | Test 1, bottleneck orders versus the rest: mean 12.0907 against 8.1374 minutes, p below 0.0001, reject H0 (p-value overstates the evidence because the cells were picked for looking worst) | p = 0.0000 | outputs/part_b_results.txt |
| 10 | Test 2, Thane versus Powai: mean 8.2602 against 8.3104 minutes, p = 0.2697, fail to reject H0 (not proof they are equal) | p = 0.2697 | outputs/part_b_results.txt |
| 11 | Regression (final model, 8734 orders, R-squared 0.6790): items 0.3472, distance_km 2.0674, evening_peak 2.5454, fruits_veg 1.5656 minutes per unit | R-squared 0.6790 | outputs/part_c_results.txt, outputs/part_c_regression.csv |
| 12 | Riders per open order was dropped because its correlation with evening_peak is -0.9607 and its coefficient in the full model was +0.2662 (wrong sign) | -0.9607 | outputs/part_c_results.txt |
| 13 | Fix ranking by estimated minutes saved over four weeks: shorter radius 0.5 km 9028.5037; evening rider capacity 7017.7456; fruits and vegetables picking 2960.5123 | see left | outputs/part_c_results.txt |
| 14 | Residual check: only Andheri is flagged, with a mean residual of +0.9345 minutes (threshold +0.5); the model misses something specific to Andheri, cause unknown | 0.9345 | outputs/part_c_residual_by_cluster.csv |

## Decision guidelines

1. **Rank by minutes saved, then check the fit.** The pure ranking by minutes saved puts the 0.5 km shorter radius first. Recommend the order evening rider capacity, then fruits and vegetables picking, then shorter radius, because evening capacity targets two of the three worst cells, while the radius fix needs new dark stores and spreads its minutes over many orders that are already on time.
2. **A difference counts as real only with a sample size and a fair test.** A small p-value on cells chosen because they looked worst overstates the evidence. Report the p-value together with that caution.
3. **Failing to reject is not proof of equality.** Never say two clusters are the same because a test was not significant.
4. **Never recommend on one number alone.** A city-wide or cluster-wide average can hide a bad cell. Always look at the cell (cluster and time band) before judging a cluster.
5. **A regression coefficient is not a guaranteed effect.** Say the estimated minutes saved are estimates and that a randomised test is needed before the effect is relied on.
6. **Write the promise exactly.** Always state whether on time means <= 10 (77.9025%) or < 10 (65.0905%).

## Guardrails (also in agent/agent_spec.md)

1. Never accept or repeat personally identifiable information. If any is pasted, ask the user to remove it.
2. Never state a number that is not in this pack. If the cost of a fix in INR is asked for, say it is not available.
3. Never claim a cause where only correlation was shown. Write "cause unknown".
4. Stay in scope and say that the data is synthetic.
