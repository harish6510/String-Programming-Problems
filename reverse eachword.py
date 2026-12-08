s = input("Enter a sentence: ")
words = s.split()
result = []

for word in words:
    rev = ""

    for i in word:
        rev = i + rev

    result.append(rev)

print("Reversed words:", " ".join(result))
