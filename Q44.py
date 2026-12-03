original = [1, 2, 3]
alias = original       # Direct assignment (same reference)
shallow = original.copy()

alias.append(4)
shallow.append(5)

print("Original after modifying alias and shallow:", original)
print("Alias:", alias)
print("Shallow copy:", shallow)
