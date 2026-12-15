import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean


def summary_table(df, key):
    """One groupby on a single key column: orders, on_time_pct, mean_delivery_min, worst first."""
    t = pd.DataFrame({
        "orders": df.groupby(key)["on_time"].count(),
        "on_time_pct": df.groupby(key)["on_time"].mean() * 100,
        "mean_delivery_min": df.groupby(key)["delivery_min"].mean(),
    })
    return t.sort_values(by="on_time_pct", ascending=True)


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = build_clean()
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell = summary_table(df, "cell")
    cell = cell[cell["orders"] >= 150]
    band = summary_table(df, "band")
    category = summary_table(df, "category")
    cluster = summary_table(df, "cluster")

    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    res = {}
    res["cells_with_150_or_more"] = int(len(cell))
    for i in range(3):
        res[f"bottleneck_{i + 1}"] = cell.index[i]
        res[f"bottleneck_{i + 1}_on_time_pct"] = float(cell["on_time_pct"].iloc[i])
    res["fourth_lowest_cell"] = cell.index[3]
    res["fourth_lowest_on_time_pct"] = float(cell["on_time_pct"].iloc[3])
    res["lowest_band"] = band.index[0]
    res["lowest_band_on_time_pct"] = float(band["on_time_pct"].iloc[0])
    res["lowest_category"] = category.index[0]
    res["lowest_category_on_time_pct"] = float(category["on_time_pct"].iloc[0])
    res["lowest_cluster"] = cluster.index[0]
    res["lowest_cluster_on_time_pct"] = float(cluster["on_time_pct"].iloc[0])

    bottleneck_cells = list(cell.index[:3])
    in_bn = df["cell"].isin(bottleneck_cells)
    res["bottleneck_orders"] = int(in_bn.sum())

    # Test 1: orders outside the bottleneck cells (a) vs inside (b)
    m_a, m_b, t, dof, p = welch_test(df.loc[~in_bn, "delivery_min"], df.loc[in_bn, "delivery_min"])
    res.update({"test1_mean_a": m_a, "test1_mean_b": m_b, "test1_t": t, "test1_df": dof,
                "test1_p_one_tail": p, "test1_reject_h0": bool(p < 0.05)})

    # Test 2: Thane (a) vs Powai (b)
    m_a, m_b, t, dof, p = welch_test(df.loc[df["cluster"] == "Thane", "delivery_min"],
                                     df.loc[df["cluster"] == "Powai", "delivery_min"])
    res.update({"test2_mean_a": m_a, "test2_mean_b": m_b, "test2_t": t, "test2_df": dof,
                "test2_p_one_tail": p, "test2_reject_h0": bool(p < 0.05)})

    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in res.items():
            f.write(f"{k} = {fmt(v)}\n")
