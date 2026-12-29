"""Random number generation and common linear algebra operations."""
import numpy as np

# Prefer the modern Generator API
rng = np.random.default_rng(seed=42)
print("Random floats:", rng.random(4))
print("Random integers:", rng.integers(1, 10, size=5))
print("Normal distribution:", rng.normal(loc=0, scale=1, size=5))
print("Uniform distribution:", rng.uniform(0, 1, size=5))
print("Binomial distribution:", rng.binomial(n=10, p=0.5, size=5))

# Vectors and matrices
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Element-wise multiplication:", a * b)
print("Dot product:", np.dot(a, b))
print("Matrix multiplication:", A @ B)
print("Transpose:\n", A.T)
print("Determinant:", np.linalg.det(A))
print("Inverse:\n", np.linalg.inv(A))
print("Eigenvalues:", np.linalg.eigvals(A))

# Solve A x = rhs
rhs = np.array([5, 11])
solution = np.linalg.solve(A, rhs)
print("Solution:", solution)
print("Check:", A @ solution)
