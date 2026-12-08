s = input("Enter a string: ")
vowels = 0
consonants = 0

for i in s:
    if i.isalpha():
        if i in "aeiouAEIOU":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
