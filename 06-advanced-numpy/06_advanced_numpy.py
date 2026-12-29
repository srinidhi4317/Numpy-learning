"""Vectorization, structured arrays, strides and memory layout."""
import numpy as np

# Vectorization: operate on whole arrays instead of Python loops
values = np.arange(1, 6)
vectorized_result = values ** 2 + 2 * values
print("Vectorized result:", vectorized_result)

# Compare conceptually with a loop-based approach
loop_result = []
for value in values:
    loop_result.append(value ** 2 + 2 * value)
print("Loop result:", loop_result)

# Structured arrays: records with named fields
people = np.array(
    [("Asha", 21, 8.5), ("Ravi", 22, 7.9)],
    dtype=[("name", "U10"), ("age", "i4"), ("score", "f4")]
)
print("Names:", people["name"])
print("Scores:", people["score"])

# Strides describe byte steps when moving along each axis
matrix = np.arange(12).reshape(3, 4)
print("Shape:", matrix.shape)
print("Strides:", matrix.strides)
print("C-contiguous:", matrix.flags["C_CONTIGUOUS"])
print("F-contiguous:", matrix.flags["F_CONTIGUOUS"])

# Transpose often changes strides and may produce a non-C-contiguous view
transposed = matrix.T
print("Transposed strides:", transposed.strides)
print("Transposed C-contiguous:", transposed.flags["C_CONTIGUOUS"])

# Useful performance habits:
# 1. Prefer vectorized NumPy operations over Python loops for array calculations.
# 2. Choose an appropriate dtype to avoid unnecessary memory use.
# 3. Use views when sharing data is intended; use copy() when independence is needed.
# 4. Avoid repeatedly growing arrays with append inside a loop.
