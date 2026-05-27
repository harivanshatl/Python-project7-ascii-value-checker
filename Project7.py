ch = input("Enter a single character: ")
print("Type =", type(ch))
a = ord(ch)
print("ASCII Value =", a)
if ch.isupper():
    print("Uppercase Alphabet")
elif ch.islower():
    print("Lowercase Alphabet")
elif ch.isdigit():
    print("Digit")
else:
    print("Special Character")