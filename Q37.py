nums = [15, 42, 8, 42, 23, 19]
unique_sorted = sorted(set(nums))
if len(unique_sorted) >= 2:
    print("Second largest element:", unique_sorted[-2])
else:
    print("Not enough unique elements.")
