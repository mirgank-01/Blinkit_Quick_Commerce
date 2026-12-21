# Chart Specification

Three charts that would carry the decision. All values are copied from `outputs/`. Charts are not drawn or submitted; this file is their specification.

## Chart 1: Where does the promise break?

- **Question:** which cluster and time band combinations have the lowest on-time rate?
- **Type and rule:** horizontal bar chart. The rule is comparison (one measure compared across categories).
- **Axes:** vertical axis lists the seven lowest cells (cluster and band), worst at the top. Horizontal axis is on-time rate in percent (orders delivered in 10 minutes or less), 0 to 100. A thin reference line marks the all-orders rate of 77.9025%.
- **Baseline:** zero. Bar length must be proportional to the value; a baseline above zero would make the Andheri bar look much worse than its neighbours relative to the truth (a lie factor above 1).
- **Colour:** one hue (blue) for all bars. The three bottleneck cells get a darker, more saturated shade of the same hue and the rest a pale shade, so saturation shows the ordered importance. A colour-blind-friendly palette (blue and orange from the Okabe-Ito set); no rainbow.
- **Table of values** (from `outputs/part_b_cell_table.csv`):

| cell | orders | on_time_pct |
|---|---|---|
| Andheri, Evening | 472 | 8.2627 |
| Koramangala, Evening | 484 | 30.5785 |
| Whitefield, Lunch | 367 | 51.4986 |
| Powai, Evening | 466 | 70.1717 |
| HSR Layout, Evening | 458 | 72.0524 |
| Thane, Evening | 452 | 73.0088 |
| Whitefield, Evening | 425 | 75.5294 |

## Chart 2: Which fix saves the most minutes?

- **Question:** how many delivery minutes would each candidate fix save over four weeks?
- **Type and rule:** vertical bar chart. The rule is comparison.
- **Axes:** horizontal axis lists the three fixes. Vertical axis is estimated minutes saved over four weeks, from 0 to 10000.
- **Baseline:** zero. Starting above zero would make the 2960.5123-minute bar look tiny next to the 9028.5037-minute bar and exaggerate the gap (lie factor above 1).
- **Colour:** one hue per fix (blue, orange, grey from a colour-blind-friendly palette), because the fixes are categories with no order. Bars are labelled with their values so colour is not the only cue.
- **Table of values** (from `outputs/part_c_results.txt`):

| fix | minutes_saved |
|---|---|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Chart 3: What does the model miss?

- **Question:** which clusters are slower than the model predicts?
- **Type and rule:** diverging horizontal bar chart. The rule is comparison against a reference value (zero, meaning the model is exactly right).
- **Axes:** vertical axis lists the six clusters, sorted from highest to lowest. Horizontal axis is mean residual in minutes (actual minus predicted), from -1 to +1, with a line at 0 and another at +0.5 (the flag threshold).
- **Baseline:** zero, which is the natural centre of a residual. Bars start from the zero line, so bar length equals the size of the miss.
- **Colour:** orange for positive residuals (slower than predicted), blue for negative (faster), with deeper saturation for larger size. Only Andheri passes the +0.5 line. Colour-blind friendly; no rainbow.
- **Table of values** (from `outputs/part_c_residual_by_cluster.csv`):

| cluster | residual |
|---|---|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

## Dashboard layout

The three charts would sit on one tiled dashboard (no overlap, equal-sized tiles) in the order of the story: Chart 1 on the left (where it breaks), Chart 2 in the middle (what to fix) and Chart 3 on the right (what the model misses). Tiles are used rather than floating objects so the page stays aligned on any screen and nothing hides another chart. Chart 1 acts as the filter for the others: clicking a cell or its cluster would highlight that cluster in Chart 3. Chart 2 is model-wide and does not change with the click. The reader gets one filter, a city selector (Mumbai or Bengaluru), so the director can look at each city on its own.
