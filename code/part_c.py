import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd
from helpers import fmt, ols_report
from part_a import build_clean

PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL = ["items", "distance_km", "evening_peak", "fruits_veg"]

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = build_clean()
    res = {}

    # C.1 multicollinearity check
    corr = df[PREDICTORS].corr()
    res["corr_riders_evening_peak"] = float(corr.loc["riders_per_open_order", "evening_peak"])
    res["corr_items_distance"] = float(corr.loc["items", "distance_km"])

    # Full model (all five predictors)
    full_table, full_r2, _ = ols_report(df[PREDICTORS], df["delivery_min"])
    res["full_model_r2"] = float(full_r2)
    res["full_model_coef_evening_peak"] = float(full_table.loc["evening_peak", "coef"])
    res["full_model_coef_riders"] = float(full_table.loc["riders_per_open_order", "coef"])

    # Final model (riders dropped)
    table, r2, n = ols_report(df[FINAL], df["delivery_min"])
    table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    res["model_n"] = int(n)
    res["model_r2"] = float(r2)
    for term in ["intercept"] + FINAL:
        res[f"coef_{term}"] = float(table.loc[term, "coef"])
        res[f"p_{term}"] = float(table.loc[term, "p_value"])

    # C.2 three fixes, sized in minutes saved
    fixes = {
        "evening_peak_capacity": res["coef_evening_peak"] * int(df["evening_peak"].sum()),
        "fruits_veg_picking": res["coef_fruits_veg"] * int(df["fruits_veg"].sum()),
        "shorter_radius_0_5km": res["coef_distance_km"] * 0.5 * n,
    }
    ranked = sorted(fixes.items(), key=lambda kv: kv[1], reverse=True)
    for i, (name, mins) in enumerate(ranked, start=1):
        res[f"fix_rank_{i}"] = name
        res[f"fix_rank_{i}_minutes_saved"] = float(mins)

    # Residuals by cluster
    def predict(row):
        p = res["coef_intercept"]
        for term in FINAL:
            p += res[f"coef_{term}"] * row[term]
        return p

    df["prediction"] = df.apply(predict, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]
    by_cluster = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    resid_table = pd.DataFrame({"residual": by_cluster})
    resid_table.to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")

    flagged = sorted(by_cluster[by_cluster > 0.5].index)
    res["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    res["top_residual_cluster"] = by_cluster.index[0]
    res["top_residual_cluster_mean"] = float(by_cluster.iloc[0])

    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in res.items():
            f.write(f"{k} = {fmt(v)}\n")
