import numpy as np
import matplotlib.pyplot as plt

# Generate 1D array (1–10)
arr = np.arange(1, 11)

# Broadcast into 10×10
arr_2d = np.tile(arr, (10, 1))

# Multiply each row by its index
arr_indexed = arr_2d * np.arange(10).reshape(-1, 1)

# 4. Plot heatmap
plt.imshow(arr_indexed, cmap='hot', interpolation='antialiased')
plt.colorbar(label="Value")
plt.title("Heatmap of Broadcasted Array × Row Index")
plt.show()
