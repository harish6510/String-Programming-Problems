s = input("Enter a sentence: ")
count = 0
words = s.split()

for i in words:
    count += 1

print("Number of words:", count)
