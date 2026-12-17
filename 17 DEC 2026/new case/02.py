    # 2. Detect missing values in tip and total_bill. (5 M) 
missing_total_bill = tips['total_bill'].isna().sum() 
missing_tip = tips['tip'].isna().sum()



print("\nMissing total_bill values:", missing_total_bill)
print("Missing tip values:", missing_tip)