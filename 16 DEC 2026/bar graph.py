# bar chart - student wise average
plt.bar(students,std_avg,color=["blue","green","orange","purple"])

plt.title("Student wise average")
plt.xlabel("students")
plt.ylabel("average marks")
plt.ylim(0,100)
plt.grid(axis="y")
plt.show()