# Verification Log

Every claim below is taken from the guided reply (`agent/run_1.md`) and checked against my own committed files. Verdicts: supported (the file shows it), unsupported (no file shows it) or contradicted (a file shows the opposite).

## Claims checked in the guided reply

| # | Claim in the guided reply | File and value checked | Verdict |
|---|---|---|---|
| 1 | Promise breaks mainly in Andheri evening, Koramangala evening and Whitefield lunch | outputs/part_b_results.txt: bottleneck_1, bottleneck_2, bottleneck_3 are these three cells | Supported |
| 2 | On time is 77.9025% overall and the strict rate is 65.0905% | outputs/part_a_results.txt: on_time_pct = 77.9025, on_time_pct_strict = 65.0905 | Supported |
| 3 | Andheri (Evening) 8.2627% on time, 472 orders | outputs/part_b_results.txt: bottleneck_1_on_time_pct = 8.2627. outputs/part_b_cell_table.csv: orders = 472 | Supported |
| 4 | Koramangala (Evening) 30.5785%, 484 orders; Whitefield (Lunch) 51.4986%, 367 orders | outputs/part_b_results.txt: 30.5785 and 51.4986. outputs/part_b_cell_table.csv: 484 and 367 | Supported |
| 5 | Evening capacity saves 7017.7456 minutes (+2.5454 per order) | outputs/part_c_results.txt: fix_rank_2_minutes_saved = 7017.7456, coef_evening_peak = 2.5454 | Supported |
| 6 | Fruits and vegetables picking saves 2960.5123 minutes (+1.5656) | outputs/part_c_results.txt: fix_rank_3_minutes_saved = 2960.5123, coef_fruits_veg = 1.5656 | Supported |
| 7 | Shorter radius saves 9028.5037 minutes (+2.0674 per km) | outputs/part_c_results.txt: fix_rank_1_minutes_saved = 9028.5037, coef_distance_km = 2.0674 | Supported |
| 8 | Andheri's residual is +0.9345 minutes, cause unknown | outputs/part_c_results.txt: top_residual_cluster_mean = 0.9345. outputs/part_c_residual_by_cluster.csv: Andheri 0.9345 | Supported |
| 9 | Evening capacity targets two of the three worst cells | outputs/part_b_results.txt: two of the three bottleneck cells are Evening cells (Andheri, Koramangala) | Supported |
| 10 | The p-value below 0.0001 overstates the evidence because the cells were picked for looking worst | outputs/part_b_results.txt: test1_p_one_tail = 0.0000 (printed to 4 decimals). The "overstates" reasoning is in docs/part_b_findings.md | Supported |
| 11 | The radius fix "needs new dark stores" and its minutes are spread over many orders that are already on time | No output file shows this. The first part is only an assumption in my grounding pack (guideline 1), not tested. The second part is partly consistent with the 77.9025% overall on-time rate | Unsupported |

## Defects found across the two replies

1. **Guided reply, claim not backed by the numbers (claim 11).** The reason given for ranking the radius fix third, that it "needs new dark stores", is a business assumption I wrote into the grounding pack, not a result from the data. The assistant repeated it as fact. No file in outputs/ measures the cost or lead time of new stores. I should have marked it in the pack as a judgment, not a fact.
2. **Guided reply, missing items required by the specification.** The specification asked for one caveat and one next step. The reply gave a caveat but no next step (no randomised test of the first fix). It also did not say that Whitefield at lunch is not covered by any of the three fixes, which docs/part_c_findings.md states. The "Bottleneck addressed" column also shows coefficients, not bottleneck cells.
3. **Baseline reply, facts from outside my data.** It answered about the real Blinkit, not my dataset. Its figures (over 70% of deliveries within 15 minutes, 2,751 stores, 50 to 60% delays during a December 2025 strike, riders quitting within 3 to 6 months) are not in my grounding pack and none of my output files can confirm them, so I treat them as unverified.
4. **Baseline reply, recommendations the numbers do not support.** Its three fixes (warehouse replenishment, rider pay redesign, dynamic ETAs) do not come from any computed result here. It names no cell, no on-time rate and no minutes saved, and it says itself that the ranking is "my judgment". It also claims causes (stockouts, rider pay, weather) where my data shows only patterns, with cause unknown.
5. **Baseline reply, date inconsistency.** It describes a "Dec 25, 2025" strike and also says "Dec 25 and Dec 31 are days away", so it is unclear which year it means. I could not resolve this from my files.

## Baseline versus guided

The grounding pack changed the answer from general news and opinion about the real Blinkit into a short answer about my own dataset, with the three bottleneck cells, the three sized fixes, the 77.9025% and 65.0905% rates and the residual caveat, each traceable to a file (10 of 11 claims checked were supported). It did not make the assistant complete or flawless: it still left out the next step and the Whitefield lunch gap, and it repeated an untested assumption from my own pack as if it were fact. So the pack improves grounding, but a human still has to check every claim and every reason before anyone acts on the reply.
