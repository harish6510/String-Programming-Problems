s = input("Enter a string: ")
freq = {}

for i in s:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for i in s:
    if freq[i] == 1:
        print("First non-repeating character:", i)
        break
else:
    print("No non-repeating character")
