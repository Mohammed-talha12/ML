# Study of Python Basic Libraries such as Statistics, Math, Numpy and Scipy
import statistics
data = [10, 20, 30, 40, 50]
mean = statistics.mean(data)
median = statistics.median(data)
stdev = statistics.stdev(data)
print(f"Mean: {mean}, Median: {median}, Standard Deviation: {stdev}")

import math
number = 16
sqrt_value = math.sqrt(number)
exp_value = math.exp(2)  # e^2
sin_value = math.sin(math.pi / 2)  # sine of 90 degrees
print(f"Square Root: {sqrt_value}, Exponential: {exp_value}, Sine: {sin_value}")

import numpy as np
array = np.array([1, 2, 3, 4, 5])
mean = np.mean(array)
squared_array = array ** 2
print(f"Array: {array}, Mean: {mean}, Squared Array: {squared_array}")

from scipy.linalg import solve
A = [[2, 1], [1, 3]]
b = [5, 6]
solution = solve(A, b)
print(f"Solution: x = {solution[0]}, y = {solution[1]}")