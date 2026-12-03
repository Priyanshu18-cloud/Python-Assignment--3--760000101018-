s = input("Enter a string: ")
cleaned = s.replace(" ", "").lower()
if cleaned == cleaned[::-1]:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
