str = """Delhi is capital of India.
Bengaluru is capital of Karnataka.
India is biggest democratic country in the world."""

print("Entered text is\n" + str)

wordcount = len(str.split())

print("\nNumber of words: ", wordcount)

count = dict()

words = str.split()

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

for word in list(count.keys()):
    print(f"{word}: {count[word]}")

findword = input("\nEnter the searching word: ")

result = str.find(findword)

if result != -1:
    print(f"{findword} is found")
else:
    print(f"{findword} is not found")
