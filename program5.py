import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["shankara", "basava", "Channa", "ranga", "mangeshi", "mohan", "annayya", "tyhammayya"],
    "Department": ["HR", "IT", "IT", "Finance", "Finance", "HR", "IT", "Finance"],
    "Salary": [50000, 70000, 65000, 60000, 75000, 52000, 72000, 80000],
    "Experience": [3, 5, 4, 6, 8, 2, 7, 10]
}

df = pd.DataFrame(data)
print("Employee DataFrame:\n", df)


dept_stats = df.groupby("Department")[["Salary", "Experience"]].mean()
print("\nAverage Salary and Experience by Department:\n", dept_stats)

top_paid = df.nlargest(3, "Salary")
print("\nTop 3 Paid Employees:\n", top_paid)


plt.figure(figsize=(8, 5))
plt.bar(df["Name"], df["Salary"], color="skyblue", edgecolor="black")
plt.title("Employee Salaries")
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.show()

