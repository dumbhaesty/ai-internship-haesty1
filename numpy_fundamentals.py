import numpy as np
import time

print("=== 1. Array Creation ===")
arr_1d = np.array([10, 20, 30, 40, 50, 60, 70, 80, 80, 90, 80, 80])
arr_2d = np.arange(1, 10).reshape(3, 3)
zeros_arr = np.zeros((2, 3))
ones_arr = np.ones((3, 2))

print('1D Array:', arr_1d)
print('3x3 Matrix:\n', arr_2d)

print("\n=== 2. Indexing, Slicing, & Reshaping ===")
# Finding indices using your exact nested loop syntax style
count = 0
print('"80" found at indices ', end='')
for i in range(12):
    if arr_1d[i] == 80:
        for j in range(count):
            if j == 0: 
                print(', ', end='')
        print(i, end='')
        count = 1 + count 
print()  
print('"80" found', count, 'times in the array.')

# Slicing 2D subgrid
print('Subgrid 2x2:\n', arr_2d[0:2, 0:2])

print("\n=== 3. Broadcasting ===")
matrix = np.array([[10, 20, 30], [40, 50, 60]])
row_vector = np.array([1, 2, 3])
broadcasted_sum = matrix + row_vector
print('Broadcast Result:\n', broadcasted_sum)

print("\n=== 4. Vectorization vs Traditional Loops ===")
size = 1000000
a = np.random.rand(size)
b = np.random.rand(size)

start = time.time()
c_loop = [a[k] + b[k] for k in range(size)]
loop_time = time.time() - start

start = time.time()
c_vector = a + b
vector_time = time.time() - start

print('Loop Time:', loop_time, 'seconds')
print('Vectorized Time:', vector_time, 'seconds')

print("\n=== 5. Linear Algebra ===")
A = np.array([[1, 2], [3, 4]])
print('Matrix Multiplication (A @ A):\n', A @ A)
print('Inverse of A:\n', np.linalg.inv(A))