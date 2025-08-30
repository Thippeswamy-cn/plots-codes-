import matplotlib.pyplot as plt

# Years (2000–2020)
years = list(range(2000, 2021))

#Population data (in millions) – sample values
population = [
    50, 52, 54, 57, 60,
    63, 67, 70, 74, 78,
    83, 88, 94, 100, 107,
    115, 123, 132, 142, 153,
    165
]

# Plot line chart
plt.figure(figsize=(10, 6))
plt.plot(years, population, marker='o', linestyle='-', color='b', linewidth=2)

#Add labels, title, grid
plt.xlabel("Year", fontsize=12)
plt.ylabel("Population (in millions)", fontsize=12)
plt.title("Population Growth of Country (2000–2020)", fontsize=14, fontweight="bold")
plt.grid(True)
plt.xticks(years, rotation=45)
plt.show()
