import pandas as pd
# Create a sample dataset
data = {
    'Feature1': [1, 2, 3, 4],
    'Feature2': [5, 6, 7, 8],
    'Label': ['A', 'B', 'A', 'B']
}
df = pd.DataFrame(data)
# Data analysis
print("Dataset Head:\n", df.head())
print("\nStatistics:\n", df.describe())


import matplotlib.pyplot as plt

#Data for plotting
x = [1, 2, 3, 4]
y1 = [5, 6, 7, 8]
y2 = [2, 4, 6, 8]

#Plotting
plt.plot(x, y1, label='Feature1', marker='o')
plt.plot(x, y2, label='Feature2', marker='s')
plt.xlabel('X-axis (Samples)')
plt.ylabel('Y-axis (Values)')
plt.title('Feature Trends')
plt.legend()
plt.grid(True)
plt.show()
#pip install matplotlib