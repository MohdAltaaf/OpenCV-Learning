import numpy as np 

a = np.array([1,2,3,4,5])
b = np.array([5,6,7,8,5])

print(a + b)


img= np.array([
    [50, 100, 150, 100, 50],
    [100, 150, 200, 150, 100],
    [50, 100, 150, 100, 50]
])
bright = np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)

print(bright)
print(np.min(bright))
print(np.mean(bright))
print(np.sum(bright))

