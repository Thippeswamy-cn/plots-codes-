import matplotlib.pyplot as plt
import numpy as np


x = np.linspace(0, 2*np.pi, 100) 
y_sin = np.sin(x)
y_cos = np.cos(x)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(x, y_sin, color="blue", linestyle="--", linewidth=2, label="Sine")
ax1.set_title("Sine Curve")
ax1.set_xlabel("X")
ax1.set_ylabel("sin(x)")
ax1.legend()
ax1.grid(True, linestyle="--", alpha=0.6)

ax2.plot(x, y_cos, color="red", linestyle="-.", linewidth=2, label="Cosine")
ax2.set_title("Cosine Curve")
ax2.set_xlabel("X")
ax2.set_ylabel("cos(x)")
ax2.legend()
ax2.grid(True, linestyle="--", alpha=0.6)


plt.suptitle("Sine and Cosine Functions", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.show()

