speeding_median = df["speeding"].median()
above_median_df = df.loc[df["speeding"] > speeding_median, ["abbrev", "speeding", "alcohol", "total"]]

print(f"Speeding median: {speeding_median:.2f} | Matching states: {len(above_median_df)}")
above_median_df.head(10)
