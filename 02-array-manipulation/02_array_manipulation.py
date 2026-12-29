"""Reshaping, joining, splitting, copying and viewing arrays."""
import numpy as np

arr = np.arange(1, 7)
matrix = arr.reshape(2, 3)
print("Reshaped:\n", matrix)
print("Flatten copy:", matrix.flatten())
print("Ravel view where possible:", matrix.ravel())

# Append, insert and delete return new arrays
print("Append:", np.append(arr, 7))
print("Insert:", np.insert(arr, 2, 99))
print("Delete:", np.delete(arr, 0))

# Joining and concatenation
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("Concatenate:", np.concatenate((a, b)))
print("Stack vertically:\n", np.vstack((a, b)))
print("Stack horizontally:", np.hstack((a, b)))

x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])
print("Join by rows (axis=0):\n", np.concatenate((x, y), axis=0))
print("Join by columns (axis=1):\n", np.concatenate((x, y), axis=1))

# Splitting
print("Split:", np.split(np.arange(8), 4))

# View vs copy
original = np.array([10, 20, 30])
view = original.view()
copy = original.copy()
view[0] = 999
print("Original changes after editing view:", original)
copy[1] = 777
print("Original after editing copy:", original)
