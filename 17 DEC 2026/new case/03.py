# 3. Fill missing tip with the median. (5 M)

median_tip = tips['tip'].median()

tips['tip'] = tips['tip'].fillna (median_tip)

print("\nMedian tip:", median_tip)

print("Missing tip values after filling:", tips['tip'].isna().sum())