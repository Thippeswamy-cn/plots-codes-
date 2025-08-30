import matplotlib.pyplot as plt

#Product names and sales data
products = ["Product A", "Product B", "Product C", "Product D", "Product E"]
sales = [120, 90, 150, 80, 200]

# Create bar chart
plt.figure(figsize=(8, 6))
bars = plt.bar(products, sales, color="skyblue", edgecolor="black")

plt.xlabel("Products", fontsize=12)
plt.ylabel("Sales (in units)", fontsize=12)
plt.title("Sales Comparison of 5 Products", fontsize=14, fontweight="bold")
plt.grid(axis="y", linestyle="--", alpha=0.7)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,   
        bar.get_height() + 5,              
        str(bar.get_height()),             
        ha="center", va="bottom", fontsize=10, fontweight="bold"
    )
plt.show()
