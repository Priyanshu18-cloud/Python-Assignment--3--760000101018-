s = input("Enter a string: ")
ch = input("Enter character to search: ")

first_idx = s.find(ch)
last_idx = s.rfind(ch)

print("First occurrence index:", first_idx)
print("Last occurrence index:", last_idx)
