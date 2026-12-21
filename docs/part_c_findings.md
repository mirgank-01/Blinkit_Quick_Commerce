# Part C Findings: Recommendation for the Regional Operations Director

All numbers come from `outputs/part_c_results.txt`, `outputs/part_c_regression.csv` and `outputs/part_c_residual_by_cluster.csv` (8734 clean orders, synthetic data). Minutes saved are estimated across the four weeks.

## (a) The three fixes in priority order

| Priority | Fix | Estimated minutes saved | Arithmetic | What it addresses |
|---|---|---|---|---|
| 1 | Evening-peak rider capacity | 7017.7456 | 2.5454 x 2757 evening orders | Two of the three bottlenecks: Andheri (Evening) (8.2627% on time) and Koramangala (Evening) (30.5785%). Evening is the lowest band at 54.2256%. |
| 2 | Fruits and vegetables picking | 2960.5123 | 1.5656 x 1891 orders | The lowest category: Fruits & Vegetables at 62.8239% on time, against 81.8526% to 82.6462% for the other four. |
| 3 | Shorter delivery radius (cut 0.5 km) | 9028.5037 | 2.0674 x 0.5 x 8734 orders | Delivery distance in every cluster, not a specific bottleneck. |

**Where my priority differs from the pure ranking.** By minutes saved alone, the radius fix comes first (9028.5037), then evening capacity (7017.7456), then fruits and vegetables (2960.5123). I put evening capacity first because it targets the places where the promise breaks worst. Cutting the radius spreads its minutes over all 8734 orders, most of which are already on time, and it needs new dark stores, which takes long to build. Fruits and vegetables picking is the smallest in minutes, but it is a process change that can start quickly and it explains the weakest category. The radius fix stays third as the long-term option. One gap remains: none of the three fixes targets the third bottleneck, Whitefield | Lunch (51.4986% on time), because the model has no lunch term. That needs a separate look.

## (b) Full model versus final model

The correlation between riders per open order and evening_peak is -0.9607, far beyond the 0.70 limit, so the two predictors carry almost the same information. In the full model, the coefficient on riders is +0.2662, which says more riders per order make deliveries slower. That makes no sense and is a sign of multicollinearity, not a real effect. The evening_peak coefficient also moved from 2.7852 (full model) to 2.5454 (final model). Dropping riders is reasonable because it duplicates evening_peak, it follows demand rather than being a lever operations sets directly, and nothing is lost: R-squared is 0.6792 in the full model and 0.6790 in the final model. The final model explains about 67.9% of the variation in delivery time. The correlation between items and distance_km is -0.0158, so those two do not double count.

## (c) The flagged cluster and the limits of the model

Andheri is the only flagged cluster, with a mean residual of +0.9345 minutes (threshold +0.5). Koramangala (+0.3145) and Whitefield (+0.1895) are below the threshold. The model gives evening one average effect for all clusters, so Andheri's orders are about 0.9345 minutes slower than the model predicts, and the other clusters are not. Something specific to Andheri is missing from the model, a lurking variable (for example a local rider shortage or store layout). Cause unknown. This also means the 7017.7456-minute estimate for the evening fix is probably too low for Andheri.

## (d) How to test the first fix as a randomised A/B experiment

- **What is randomised:** evening shifts at each dark store (store and date), because riders are shared within a store and individual orders cannot be separated. Eligible evening shifts at the Andheri and Koramangala stores are randomly split.
- **Test group:** shifts with extra rider capacity added. **Control group:** shifts run as normal.
- **Metric:** share of evening orders delivered in 10 minutes or less (on_time_pct). Mean delivery time is a second check.
- **H0:** the on-time rate in test shifts is less than or equal to the rate in control shifts. **H1:** the on-time rate in test shifts is higher.
- **Alpha:** 0.05, one-tailed, run for 4 weeks.
- **Caveat:** the regression only shows correlation. Evening and low rider supply are almost the same thing in this data (correlation -0.9607), so the model cannot say that adding riders will cut 2.5454 minutes per order. The experiment may show a smaller or larger effect, and extra riders cost money (amount not in this data).
