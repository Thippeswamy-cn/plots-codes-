import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Create 90-day daily sales time series
date_range = pd.date_range(start="2025-01-01", periods=90, freq="D")
sales = np.random.randint(100, 500, size=90)  # random sales between 100–500

df = pd.DataFrame({"Date": date_range, "Sales": sales})
df.set_index("Date", inplace=True)
print("Daily Sales Data:\n", df.head())

# Resample weekly & monthly
weekly_sales = df["Sales"].resample("W").sum() # total sales per week
monthly_sales = df["Sales"].resample("M").sum() # total sales per month

print("\nWeekly Sales:\n", weekly_sales)
print("\nMonthly Sales:\n", monthly_sales)

# Plot daily, weekly, and monthly trends
plt.figure(figsize=(12, 6))

plt.plot(df.index, df["Sales"], label="Daily Sales", alpha=0.6)
plt.plot(weekly_sales.index, weekly_sales, label="Weekly Sales", linewidth=2, marker="o")
plt.plot(monthly_sales.index, monthly_sales, label="Monthly Sales", linewidth=3, marker="s")

plt.title("Daily, Weekly, and Monthly Sales Trends")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.show()

