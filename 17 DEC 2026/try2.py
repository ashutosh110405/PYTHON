#histogram  product price distribution
plt.hist(
    df["Price"],
    bins=6,
    color="orange",
    edgecolor="green"
)
plt.title("Distribution of Product Price")
plt.xlabel("Product Price")
plt.ylabel("No. of Product")
plt.show()