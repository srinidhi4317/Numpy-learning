"""Missing values, selection, unique counts and file input/output."""
import numpy as np
from pathlib import Path

data = np.array([12.0, 15.0, np.nan, 18.0, np.nan, 20.0])

# Missing values
missing_mask = np.isnan(data)
print("Missing mask:", missing_mask)
print("Missing count:", np.sum(missing_mask))
mean_value = np.nanmean(data)
filled = np.where(missing_mask, mean_value, data)
print("Mean ignoring NaN:", mean_value)
print("Filled data:", filled)

# Selection and conditional replacement
scores = np.array([45, 67, 82, 91, 58])
print("Above 70:", scores[scores > 70])
print("Pass/fail labels:", np.where(scores >= 60, "Pass", "Fail"))
conditions = [scores >= 85, scores >= 60]
choices = ["A", "B"]
print("Grades:", np.select(conditions, choices, default="C"))

# Unique values and frequencies
items = np.array([1, 2, 2, 3, 3, 3, 4])
unique_values, counts = np.unique(items, return_counts=True)
print("Unique:", unique_values)
print("Counts:", counts)
print("Bincount:", np.bincount(items))

# Save and load arrays
np.save("sample_array.npy", filled)
loaded = np.load("sample_array.npy")
print("Loaded:", loaded)

# Save/load multiple arrays
np.savez("sample_data.npz", scores=scores, filled=filled)
with np.load("sample_data.npz") as saved:
    print("Saved scores:", saved["scores"])

# Text files: examples (files must exist before loading)
# np.loadtxt("numbers.txt", delimiter=",")
# np.genfromtxt("data_with_missing.csv", delimiter=",", skip_header=1)
