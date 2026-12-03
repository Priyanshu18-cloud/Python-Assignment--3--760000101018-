nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_count = sum(1 for x in nums if x % 2 == 0)
odd_count = sum(1 for x in nums if x % 2 != 0)

print("Even count:", even_count)
print("Odd count:", odd_count)
