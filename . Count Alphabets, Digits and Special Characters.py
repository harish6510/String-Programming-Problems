s = input("Enter a string: ")
alphabets = 0
digits = 0
special = 0

for i in s:
    if i.isalpha():
        alphabets += 1
    elif i.isdigit():
        digits += 1
    elif not i.isspace():
        special += 1

print("Alphabets:", alphabets)
print("Digits:", digits)
print("Special characters:", special)
