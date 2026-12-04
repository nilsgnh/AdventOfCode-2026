import pandas as pd

with open("input.txt") as f:
    df = pd.DataFrame([int(x) for x in f.read().splitlines()], columns=["value"])

counted_vals = df["value"].value_counts()

res1 = res2 = 1

for i1,i2 in zip(counted_vals.index[:3], counted_vals.index[-3:]):
    res1 *= i1
    res2 *= i2

print(f"Part 1: {res1}, Part 2: {res2}")
