t = (10, 20, 30)
print("Original tuple:", t)
# Tuples are immutable: t[0] = 99 would raise TypeError
modified = t + (40,)
print("Modified tuple via concatenation:", modified)
