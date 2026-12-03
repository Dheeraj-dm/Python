# import random

# score = random.randint(1,7)
# print(score)

l = ["good","bad"]

with open("read.txt", "r") as file:
    text = file.read()

for word in l:
    text = text.replace(word,"#" * len(word))

with open("read.txt", "w") as file:
    file.write(text)