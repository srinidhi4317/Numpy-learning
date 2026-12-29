"""Broadcasting, universal functions, statistics and Boolean filtering."""
import numpy as np

# Broadcasting: a scalar is applied to every array element
arr = np.array([1, 2, 3, 4])
print("Add scalar:", arr + 10)

# Compatible shapes: (2, 3) and (3,)
matrix = np.array([[1, 2, 3], [4, 5, 6]])
row = np.array([10, 20, 30])
print("Broadcasting:\n", matrix + row)

# Universal functions (ufuncs)
values = np.array([1, 4, 9, 16], dtype=float)
print("Square roots:", np.sqrt(values))
print("Squares:", np.square(values))
print("Absolute:", np.abs([-2, -1, 0, 1]))
print("Rounded:", np.round([1.234, 5.678], 2))

# Aggregations and axis
data = np.array([[1, 2, 3], [4, 5, 6]])
print("Total:", np.sum(data))
print("Column totals (axis=0):", np.sum(data, axis=0))
print("Row totals (axis=1):", np.sum(data, axis=1))
print("Mean / median / std:", np.mean(data), np.median(data), np.std(data))
print("75th percentile:", np.percentile(data, 75))

# Comparisons and Boolean masks
scores = np.array([45, 67, 82, 91, 58])
mask = scores >= 60
print("Mask:", mask)
print("Passing scores:", scores[mask])
print("Above 50 and below 90:", scores[(scores > 50) & (scores < 90)])
print("Replace values below 60:", np.where(scores < 60, 60, scores))
