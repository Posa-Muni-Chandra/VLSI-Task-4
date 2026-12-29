"""Task 04 functional model. Run: python simulate.py"""
import pandas as pd

def evaluate(row):
    fields = ["reset", "enable", "input_a", "input_b"]
    values = [row.get(k) for k in fields]
    if any(pd.isna(v) for v in values):
        return None
    if any(v not in (0, 1) for v in values):
        return None
    return int(row["reset"] == 0 and row["enable"] == 1
               and row["input_a"] == 1 and row["input_b"] == 1)

data = pd.read_csv("original_practice-data-4.csv")
data["observed_output"] = data.apply(evaluate, axis=1)
data["match_expected"] = data["observed_output"] == data["expected_output"]
data.to_csv("simulation-results-reproduced.csv", index=False)
print(f"Matched {int(data['match_expected'].sum())}/{len(data)} supplied rows")
