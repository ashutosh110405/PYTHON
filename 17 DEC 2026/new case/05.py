# 5. scatter plot : total pill vs tip .
plt.figure(figsize=(8, 6))

plt.scatter (tips['total_bill'], tips['tip'])

plt.xlabel('Total Bill ($)')

plt.ylabel('Tip ($)')

plt.title('Scatter Plot: Total Bill vs Tip')

plt.grid(True)

plt.show()