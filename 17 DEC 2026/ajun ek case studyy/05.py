fig, ax = plt.subplots(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="alcohol",
    y="speeding",
    ax=ax,
    color="#1f77b4",
    edgecolor="black",
    alpha=0.85,
)

ax.set_title("Alcohol-Related Crashes vs. Speeding Rate", fontsize=13)
ax.set_xlabel("Alcohol")
ax.set_ylabel("Speeding")
ax.grid(True, linestyle="--", alpha=0.4)

fig.tight_layout()
plt.show()
