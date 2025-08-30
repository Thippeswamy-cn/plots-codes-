import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Create sample online store sales dataset
np.random.seed(42)  # reproducibility
dates = pd.date_range(start="2025-01-01", periods=200, freq="D")

data = {
    "Product": np.random.choice(
        ["Laptop", "Phone", "Tablet", "Headphones", "Camera", "Shoes", "Shirt", "Watch"],
        size=200
    ),
    "Category": np.random.choice(
        ["Electronics", "Fashion"],
        size=200
    ),
    "Price": np.random.randint(500, 5000, size=200),
    "Quantity": np.random.randint(1, 5, size=200),
    "Date": np.random.choice(dates, size=200)
}

df = pd.DataFrame(data)

# Compute revenue column
df["Revenue"] = df["Price"] * df["Quantity"]
print("Sample Data:\n", df.head())

# Revenue per category
category_revenue = df.groupby("Category")["Revenue"].sum()
print("\nRevenue per Category:\n", category_revenue)

#Top 5 products by revenue
top_products = df.groupby("Product")["Revenue"].sum().nlargest(5)
print("\nTop 5 Products by Revenue:\n", top_products)

# Monthly revenue trend
monthly_revenue = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].sum()
print("\nMonthly Revenue Trend:\n", monthly_revenue)

# Visualization
plt.figure(figsize=(14, 10))

# (a) Revenue per Category - Pie Chart
plt.subplot(2, 2, 1)
plt.pie(category_revenue, labels=category_revenue.index, autopct="%1.1f%%", startangle=90)
plt.title("Revenue Share by Category")

# (b) Top 5 Products
plt.subplot(2, 2, 2)
top_products.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Top 5 Products by Revenue")
plt.ylabel("Revenue")

# (c) Monthly Revenue Trend
plt.subplot(2, 2, 3)
monthly_revenue.plot(marker="o", linestyle="-", color="green")
plt.title("Monthly Revenue Trend")
plt.ylabel("Revenue")

# (d) Price vs Quantity Correlation
plt.subplot(2, 2, 4)
sns.scatterplot(x="Price", y="Quantity", size="Revenue", data=df, hue="Category", alpha=0.7)
plt.title("Price vs Quantity (with Revenue Size)")

plt.tight_layout()
plt.show()
