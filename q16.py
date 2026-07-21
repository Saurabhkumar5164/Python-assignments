import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Original Array:")
print(arr)


result = arr[arr > 50]

print("\nElements greater than 50:")
print(result)


arr[arr > 50] = 999

print("\nModified Array:")
print(arr)