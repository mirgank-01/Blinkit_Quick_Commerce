# Part B Findings: Where the 10-minute promise breaks

All numbers come from `outputs/part_b_results.txt` and the four tables in `outputs/` (clean table, 8734 orders, synthetic data). On time means `delivery_min <= 10`.

## (a) The three bottleneck patterns

The cell table has 24 cells (cluster and time band), all with at least 150 orders. The three lowest on-time rates are:

1. **Andheri | Evening**: 8.2627% on time (472 orders)
2. **Koramangala | Evening**: 30.5785% on time (484 orders)
3. **Whitefield | Lunch**: 51.4986% on time (367 orders)

Together they hold 1323 orders. The fourth-lowest cell is Powai | Evening at 70.1717%. That is 70.1717 - 51.4986 = 18.6731 points above the third bottleneck, so there is a clear gap between the three bottlenecks and the rest. (The best cell, Koramangala | Afternoon, is at 92.6056%.)

## (b) Lowest band, category and cluster

- Lowest band: **Evening** at 54.2256% (against 91.5690% for Afternoon).
- Lowest category: **Fruits & Vegetables** at 62.8239% (the other four categories are all between 81.8526% and 82.6462%).
- Lowest cluster: **Andheri** at 64.9351%.

A cluster-level average alone would have hidden the pattern. Andheri's 64.9351% looks like a moderate problem, but its evening cell is at 8.2627% while its other bands sit at about 92%. Whitefield looks mid-table at 76.5722% as a cluster, yet its lunch cell is at 51.4986%, and nothing in the cluster average points to lunch. The problem is in specific cluster and hour combinations, not in whole clusters.

## (c) The boundary note: on_time_pct versus on_time_pct_strict

On-time is 77.9025% when "within 10 minutes" is written as `<= 10`, and 65.0905% when it is written as `< 10`. The difference is 77.9025 - 65.0905 = 12.8120 percentage points of orders that took exactly 10 minutes. Delivery times are whole minutes, so many orders land on exactly 10. The promise must therefore be written down as `<= 10` or `< 10` before anyone reports a rate. This project uses `<= 10`.

## (d) Test 1: bottleneck orders versus the rest

- **H0:** mean delivery time of the other orders is greater than or equal to that of the bottleneck orders.
- **H1:** the other orders are faster on average (mean(a) < mean(b)).
- **alpha:** 0.05, one-tailed.
- **Result:** mean of other orders 8.1374 minutes, mean of bottleneck orders 12.0907 minutes (difference 3.9533 minutes), t = -52.8482, df = 1676.2445, p = 0.0000 (below 0.0001).
- **Decision:** reject H0, because p is below 0.05.
- **Type I error here:** concluding that the bottleneck cells are really slower when they are not, so operations would spend money fixing clusters and hours that are fine.
- **Caution:** the p-value overstates the evidence. The three cells were picked because they looked worst, so the comparison is not a fair coin-toss test. Picking the lowest cells guarantees a gap, and the p-value does not account for that selection.

## (e) Test 2: Thane versus Powai (control)

- **H0:** Thane orders are not faster than Powai orders. **H1:** Thane orders are faster on average. alpha = 0.05.
- **Result:** Thane mean 8.2602 minutes, Powai mean 8.3104 minutes (difference 0.0502), t = -0.6139, df = 2882.7790, p = 0.2697.
- **Decision:** fail to reject H0, because p is above 0.05.
- Failing to reject is not proof that the two clusters are equal. It only means this sample does not show a difference. A small real gap could exist and be missed.
- **Type II error here:** concluding Thane and Powai perform the same when Thane really is faster, so a practice that works in Thane would not be copied to Powai.

## (f) Where, but not why

A cell-level pattern shows where the promise breaks, not why. Correlation is not causation. For example, Andheri's evening slowness could be caused by fewer riders being online in the evening (riders per open order), not by anything about Andheri itself. That makes rider availability a possible lurking variable. Part C tests this with a regression.
