print("Missing values per column:\n", df.isna().sum())

mean_val = df["not_distracted"].mean()
df["not_distracted"] = df["not_distracted"].fillna(mean_val)

print("\nRemaining missing in 'not_distracted':", df["not_distracted"].isna().sum())

