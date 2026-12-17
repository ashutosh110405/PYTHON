import pandas as pd
import matplotlib.pyplot as plt
# read sales dataset
df = pd.read_csv("sales.csv")
# print(df.head())

# create revenue column
df["Revenue"] = df["Quantity"] * df["Price"]
print(df)

# Bar chart - category wise revenue
cat_revenue = df.groupby("Category")["Revenue"].sum()
print(cat_revenue)

# Visualization
cat_revenue.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)
plt.title("Category wise revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.show()

# Pie chart - Category wise quantity sold
cat_qty = df.groupby("Category")["Quantity"].sum()
plt.pie(
    cat_qty,
    labels=cat_qty.index,
    autopct="%1.11f%%",
    startangle=90
)
plt.title("Category wise quantity sold")
plt.show()