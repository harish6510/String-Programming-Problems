s = input("Enter a sentence: ")
words = s.split()
longest = ""

for i in words:
    if len(i) > len(longest):
        longest = i

print("Longest word:", longest)
print("Length:", len(longest))
