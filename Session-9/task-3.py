# <p>Calculate the revenue figures in 'gym_numpy_case.ipynb': `plan_total`
# as `fee_clean * plan_months` with a 10% discount on 12-month plans and
# 5% on 6-month plans using nested `np.where()`, `cost_per_visit` as
# `fee_clean` divided by `visits_clean`, and `active = visits_clean >= 8`.
# Print the total revenue and the percentage of active members to one
# decimal. Hint: Divide by `np.clip(visits_clean, 1, None)` so members
# with 0 visits do not cause a divide-by-zero warning.</p>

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

cost_per_visit = fee_clean / np.clip(visits_clean, 1, None)
active = visits_clean >= 8

total_revenue = np.sum(plan_total)
active_pct = np.mean(active) * 100

print(f"Total revenue: {total_revenue:,.2f}")
print(f"Active members: {active_pct:.1f}%")
print("Mean cost per visit:", round(float(np.mean(cost_per_visit)), 2))
