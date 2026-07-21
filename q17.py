import numpy as np

A = np.array([
    [1,2],
    [3,4]
])

B = np.array([
    [5,6],
    [7,8]
])

print("Matrix A")
print(A)

print("\nMatrix B")
print(B)

result = np.matmul(A,B)

print("\nMatrix Multiplication")
print(result)


detA = np.linalg.det(A)

print("\nDeterminant of A")

print(detA)