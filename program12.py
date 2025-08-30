import matplotlib.pyplot as plt

categories = ["Rent", "Food", "Travel", "Savings", "Others"]
expenses = [1200, 800, 300, 600, 200]  


plt.figure(figsize=(7,7))
plt.pie(
    expenses,
    labels=categories,
    autopct="%.1f%%",    
    startangle=140,         
    colors=["lightblue", "lightgreen", "orange", "gold", "pink"],
    shadow=True,           
    explode=[0.05, 0, 0, 0, 0] 
)

plt.title("Monthly Expenses Distribution", fontsize=14, fontweight="bold")

plt.show()
