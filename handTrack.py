import numpy as np
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
    [100,110, 120]
])
print(arr.shape)
reshaped = arr.reshape(2, 6)
print(reshaped)
reshaped = reshaped.reshape(2,2,3)
print(reshaped)
flat = arr.flatten()
print(flat)
print(arr.T)