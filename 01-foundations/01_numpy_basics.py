"""NumPy foundations: arrays, dimensions, shape, size and dtype."""
import numpy as np

# Create arrays
one_d = np.array([10, 20, 30, 40])
two_d = np.array([[1, 2, 3], [4, 5, 6]])
zeros = np.zeros((2, 3))
ones = np.ones((2, 2))
sequence = np.arange(0, 10, 2)
evenly_spaced = np.linspace(0, 1, 5)

print("1-D:", one_d)
print("2-D:\n", two_d)
print("Zeros:\n", zeros)
print("Ones:\n", ones)
print("arange:", sequence)
print("linspace:", evenly_spaced)

# Array information
print("Dimensions:", two_d.ndim)
print("Shape:", two_d.shape)
print("Total elements:", two_d.size)
print("Data type:", two_d.dtype)

# Indexing and slicing
print("First element:", one_d[0])
print("Last element:", one_d[-1])
print("Slice:", one_d[1:3])
print("First row:", two_d[0])
print("Second column:", two_d[:, 1])

# Basic methods
print("Sum:", one_d.sum())
print("Minimum:", one_d.min())
print("Maximum:", one_d.max())
print("Mean:", one_d.mean())
