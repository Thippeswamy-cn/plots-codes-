import pandas as pd
data = {
    "Name": ["ranga", "shama", "channa", "abhaya", "eshvara"],
    "Math": [85, 78, 92, 70, 88],
    "Science": [90, 82, 85, 65, 95],
    "English": [88, 80, 91, 72, 84]
}
df = pd.DataFrame(data)
df["Total"] = df[["Math", "Science", "English"]].sum(axis=1)
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)


max_total = df["Total"].max()
toppers = df[df["Total"] == max_total]


df_sorted = df.sort_values(by="Total", ascending=False)

print("Original DataFrame:\n", df)
print("\nTopper(s):\n", toppers)
print("\nSorted by Total:\n", df_sorted)
