import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

CLUSTERS = {"andheri": "Andheri", "andheri w": "Andheri", "powai": "Powai", "thane": "Thane",
            "koramangala": "Koramangala", "kormangala": "Koramangala",
            "whitefield": "Whitefield", "white field": "Whitefield",
            "hsr": "HSR Layout", "hsr layout": "HSR Layout"}


def clean_cluster(text):
    return CLUSTERS[text.strip().lower()]


def clean_category(text):
    return text.strip().lower().replace("and", "&").title()


def band_of(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    return "Evening"


def hour_of(ts):
    return int(ts[11:13])


def build_clean():
    """Apply the pinned cleaning rules in order. Returns (clean table, results dict)."""
    raw = load_csv("data/orders_raw.csv")
    res = {}

    # Rule 1: exact duplicates
    df = drop_exact_duplicates(raw).copy()
    res["raw_rows"] = len(raw)
    res["duplicate_rows"] = len(raw) - len(df)
    res["rows_after_dedupe"] = len(df)

    # Rule 2: count the defects before changing anything
    res["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    res["impossible_delivery"] = int((df["delivery_min"] > 90).sum())
    res["impossible_distance"] = int((df["distance_km"] > 10).sum())
    res["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    res["distinct_category_spellings_before"] = count_distinct(df["category"])

    # Rule 3: standardise text
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    res["distinct_cluster_after"] = count_distinct(df["cluster"])
    res["distinct_category_after"] = count_distinct(df["category"])

    # Rule 4: compute both medians first, then replace impossible values
    med_delivery = df.loc[df["delivery_min"] <= 90, "delivery_min"].median()
    med_distance = df.loc[df["distance_km"] <= 10, "distance_km"].median()
    res["median_valid_delivery"] = float(med_delivery)
    res["median_valid_distance"] = float(med_distance)
    df.loc[df["delivery_min"] > 90, "delivery_min"] = med_delivery
    df.loc[df["distance_km"] > 10, "distance_km"] = med_distance

    # Rule 5: drop blank delivery times
    df = df.dropna().copy()

    # Rule 6: derived columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(hour_of)
    df["band"] = df["order_hour"].map(band_of)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    res["rows_clean"] = len(df)
    res["distinct_order_dates"] = count_distinct(df["order_date"])
    res["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    res["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    res["on_time_pct"] = float(df["on_time"].mean() * 100)
    res["on_time_pct_strict"] = float(df["on_time_strict"].mean() * 100)
    res["mean_delivery_min"] = float(df["delivery_min"].mean())
    res["median_delivery_min"] = float(df["delivery_min"].median())
    res["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    res["evening_peak_orders"] = int(df["evening_peak"].sum())
    return df, res


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)

    raw = load_csv("data/orders_raw.csv")
    fingerprint = [
        f"orders_raw.csv rows = {len(raw)}",
        f"sum of items = {int(raw['items'].sum())}",
        f"sum of store_id = {int(raw['store_id'].sum())}",
    ]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")

    _, results = build_clean()
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

