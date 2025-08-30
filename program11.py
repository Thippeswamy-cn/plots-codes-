import matplotlib.pyplot as plt
import numpy as np


np.random.seed(42) 

heights = np.random.normal(165, 10, 50)
weights = np.random.normal(65, 12, 50)  

genders = np.random.choice(["Male", "Female"], size=50)


plt.figure(figsize=(8,6))
for gender, color in zip(["Male", "Female"], ["blue", "pink"]):
    plt.scatter(
        heights[genders == gender],
        weights[genders == gender],
        label=gender,
        color=color,
        alpha=0.7,
        edgecolor="black"
    )


plt.xlabel("Height (cm)", fontsize=12)
plt.ylabel("Weight (kg)", fontsize=12)
plt.title("Height vs Weight of 50 Random People", fontsize=14, fontweight="bold")
plt.legend(title="Gender")
plt.grid(True, linestyle="--", alpha=0.6)


plt.show()
