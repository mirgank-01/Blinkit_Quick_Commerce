# KPI Tree: On-time delivery rate

All values come from `outputs/part_a_results.txt` (clean table, 8734 orders, 5 October to 1 November 2026, synthetic data). On time means `delivery_min <= 10`.

## North Star

| Metric | Formula or column | Value | Owner |
|---|---|---|---|
| On-time delivery rate | `on_time_pct` = mean(on_time) x 100 | 77.9025 | Head of Quick-Commerce Operations |

## Influencing metrics (what operations can move)

| Metric | Formula or column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Evening-peak share | `evening_peak_orders / rows_clean` = 2757 / 8734, as a percentage | 31.5663 | Evening orders (19:00 to 22:59) are slower because fewer riders are free, so a larger evening share pulls the on-time rate down. | Demand and Pricing Manager |
| Fruits and vegetables share | `fruits_veg_orders / rows_clean` = 1891 / 8734, as a percentage | 21.6510 | Fruits and vegetables take longer to pick, so a higher share of them lowers the on-time rate. | Dark-Store Operations Manager |
| Mean delivery time | `mean_delivery_min` | 8.7362 | The rate is the share of orders at or under 10 minutes, so a higher mean time pushes more orders past the line. | Last-Mile Delivery Manager |
| Daily order volume | `rows_clean / distinct_order_dates` = 8734 / 28 | 311.9286 | More orders per day compete for the same riders and pickers, which raises waiting time at peak. | Demand and Pricing Manager |

## Guardrails (must not be harmed while pushing the North Star)

| Metric | Formula or column | Current value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Strict on-time rate | `on_time_pct_strict` = mean(delivery_min < 10) x 100 | 65.0905 | If teams only chase the 10-minute line, orders could bunch at exactly 10 minutes, so the strict rate would fall even as the North Star rises. | Head of Quick-Commerce Operations |
| Median delivery time | `median_delivery_min` | 9.0000 | Fast fixes aimed at borderline orders can leave the typical order no faster, or slower, while the rate looks better. | Last-Mile Delivery Manager |
| Blank share | `blank_delivery_min / rows_after_dedupe` = 266 / 9000, as a percentage | 2.9556 | If late orders are the ones left unrecorded, the North Star looks better only because the slow orders vanish from the data. | Data and Analytics Lead |

## Descriptive, predictive or prescriptive

The tree is descriptive: it records what happened over four weeks and which levers feed the North Star. Part C adds a regression that estimates how many minutes each lever costs, which moves it towards prescriptive by sizing and ranking three fixes.
