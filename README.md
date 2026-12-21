# Blinkit Delivery SLA Diagnostic: Decision Pack

Course project, Business Analytics with Gen and Agentic AI, BITSoM. The question: where does the 10-minute delivery promise break, why, and which three fixes should operations make first. The data is synthetic; it is not Blinkit's real data.

## Run order

Run every command from the repository root (Python 3.9 or newer, packages in `requirements.txt`):

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

`generate_data.py` writes `data/orders_raw.csv`. The `data/` folder is not committed because anyone can regenerate it. Each script writes its files into `outputs/`.

## Fingerprint

These lines come from `outputs/fingerprint.txt` and match the reference data:

```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Why each cleaning rule is reasonable (Part A)

1. **Drop exact duplicates (keep the first).** An identical copy of a whole row is the same order recorded twice, so keeping both would count one order two times (60 rows removed).
2. **Count the defects before changing anything.** Counting after the fixes would show zero problems, so the counts are taken on the de-duplicated table and then reported as they were.
3. **Standardise cluster and category text.** Spelling differences such as "andheri", "Andheri W" and "Andheri" are one cluster, so mapping them to one name stops groupby from splitting a cluster (17 cluster spellings become 6, 10 category spellings become 5).
4. **Replace impossible values with the median of the valid values.** A delivery over 90 minutes or a distance over 10 km is a typing error, and the median is steady and not pulled by extremes. Both medians (delivery 9.0000, distance 1.8000) were computed on the de-duplicated table from valid values only, before anything was replaced.
5. **Drop blank delivery times rather than fill them.** The delivery time is the outcome we study, so filling it would invent the thing we measure and make the on-time rate look more certain than it is (266 rows dropped, 2.9556% of orders).
6. **Add derived columns.** Date, hour, time band and the 0/1 flags (on_time, on_time_strict, fruits_veg, evening_peak) are fixed once, so every Part uses the same definitions. An order at exactly 10 minutes is on time (`<= 10`).

## Results and documents

| Part | Code | Outputs | Documents |
|---|---|---|---|
| A | `code/part_a.py` | `outputs/fingerprint.txt`, `outputs/part_a_results.txt` | `docs/kpi_tree.md`, `docs/data_dictionary.md` |
| B | `code/part_b.py` | `outputs/part_b_results.txt` and four tables | `docs/part_b_findings.md` |
| C | `code/part_c.py` | `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, `outputs/part_c_residual_by_cluster.csv` | `docs/part_c_findings.md` |
| D | none | none | `agent/agent_spec.md`, `agent/grounding_pack.md`, `agent/baseline_run.md`, `agent/run_1.md`, `agent/verification_log.md`, `docs/chart_spec.md`, `docs/executive_memo.md` |

## AI-help note

An AI assistant (Claude) helped draft and debug the Python code and the first drafts of the documents. I ran the code, checked every number against the files in `outputs/`, and can explain every line.
