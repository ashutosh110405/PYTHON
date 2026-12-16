plt.plot(
    subjects,
    sub_avg,
    color="red",
    marker="*",
    linestyle="-",
    linewidth=2,
    markersize=8
)
plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Avg MArks")

plt.ylim(0,100)
plt.grid(True)
plt.show()