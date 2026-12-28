# <p>Finish 'gym_numpy_case.ipynb' with a summary report: build
# `plan_summary` of shape (4, 4) with one row per value of
# `np.unique(plan_months)` holding plan length, member count, mean visits
# rounded to 1 decimal and total `plan_total`, using Boolean masks inside
# a loop, and print it as a formatted table. Also print the 25th, 50th and
# 75th `np.percentile()` of `visits_clean` and the ids of the 5 most
# frequent visitors using `np.argsort()`. Run Restart & Run All and submit.</p>

import numpy as np

np.random.seed(11)

member_id = np.arange(1, 151)
age = np.random.randint(18, 61, 150)
plan_months = np.random.choice([1, 3, 6, 12], size=150, p=[0.4, 0.3, 0.2, 0.1])
monthly_fee = np.random.choice([800.0, 1200.0, 1500.0], size=150)
visits = np.random.randint(0, 31, 150)

visit_damage_idx = np.random.choice(150, size=8, replace=False)
visits[visit_damage_idx] = -1

fee_damage_idx = np.random.choice(150, size=5, replace=False)
monthly_fee[fee_damage_idx] = np.nan

visits_clean = visits.astype(float)
visits_clean = np.where(visits_clean == -1, np.nan, visits_clean)
visits_clean = np.where(np.isnan(visits_clean), np.nanmean(visits_clean), visits_clean)
visits_clean = np.round(visits_clean)

fee_clean = np.where(np.isnan(monthly_fee), np.nanmean(monthly_fee), monthly_fee)

plan_total = np.where(
    plan_months == 12,
    fee_clean * plan_months * 0.90,
    np.where(
        plan_months == 6,
        fee_clean * plan_months * 0.95,
        fee_clean * plan_months,
    ),
)

unique_plans = np.unique(plan_months)
plan_summary = np.zeros((len(unique_plans), 4), dtype=float)

for i, plan in enumerate(unique_plans):
    mask = plan_months == plan
    plan_summary[i, 0] = plan
    plan_summary[i, 1] = np.sum(mask)
    plan_summary[i, 2] = np.round(np.mean(visits_clean[mask]), 1)
    plan_summary[i, 3] = np.sum(plan_total[mask])

assert plan_summary.shape == (4, 4)

print("Plan Summary Table")
print("-" * 58)
print(f"{'Plan (Months)':>13} | {'Members':>7} | {'Mean Visits':>11} | {'Total Revenue':>18}")
print("-" * 58)
for row in plan_summary:
    print(f"{int(row[0]):>13} | {int(row[1]):>7} | {row[2]:>11.1f} | {row[3]:>18,.2f}")
print("-" * 58)

p25, p50, p75 = np.percentile(visits_clean, [25, 50, 75])
print(f"\nVisits Percentiles (visits_clean) -> 25th: {p25:.1f}, 50th: {p50:.1f}, 75th: {p75:.1f}")

top5_indices = np.argsort(visits_clean)[-5:][::-1]
top5_ids = member_id[top5_indices]
top5_visits = visits_clean[top5_indices].astype(int)
print(f"Top 5 most frequent visitor IDs: {top5_ids.tolist()} (visits: {top5_visits.tolist()})")
