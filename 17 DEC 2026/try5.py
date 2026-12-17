#line plot - Revenue by Order
plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="orange",
    marker="*",
)

plt.title("Revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(False)
plt.show()