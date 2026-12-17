# 4. Rank customers by tip percentage. (5 M)

tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100
tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)

print("\nTop 5 ranked customers by tip percentage:")

print(tips[['total_bill', 'tip', 'tip_percent', 'tip_rank']].head())