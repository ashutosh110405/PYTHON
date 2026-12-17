#1. Extract total_bill and tip as NumPy arrays. (2 M)

total_bill_np = tips['total_bill'].to_numpy()

tip_np = tips['tip'].to_numpy()

print("NumPy Array - total_bill;\n", total_bill_np[:10])

print("NumPy Array - tip: \n", tip_np[:10])