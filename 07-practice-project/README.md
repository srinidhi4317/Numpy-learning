# Mini-project: Student Marks Analysis

**Status: Completed.** The solution is available in [student_marks_analysis.py](./student_marks_analysis.py).

## Goal

Use NumPy to clean a small marks array, calculate statistics, filter results, count unique values, and save the cleaned data.

## Starter data

```python
import numpy as np

marks = np.array([85, 90, np.nan, 72, 95, np.nan, 68, 90, 78], dtype=float)
```

## Completed tasks

1. Display the array and its shape, size, and dtype.
2. Find missing entries using `np.isnan()`.
3. Count missing values using `np.sum()`.
4. Calculate the average while ignoring missing values using `np.nanmean()`.
5. Replace missing values with the average using `np.where()`.
6. Calculate mean, median, minimum, maximum, and standard deviation.
7. Filter and display marks greater than or equal to 80.
8. Find unique marks and their frequencies using `np.unique(return_counts=True)`.
9. Save the cleaned array to a `.npy` file and load it again.
10. Print a short summary of the results.

## Concepts practised

- Missing-value detection and replacement
- Descriptive statistics
- Boolean filtering
- Unique values and frequency counts
- NumPy file input/output
