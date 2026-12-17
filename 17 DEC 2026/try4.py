#scatter plot - quantity vs revenue
plt.scatter(
    df["Quantity"],
    df["Revenue"],
    color="green",
    s=80
)

plt.title(" quantity vs revenue")
plt.xlabel("Quantity")
plt.ylabel("green")
plt.grid(True)
plt.show()