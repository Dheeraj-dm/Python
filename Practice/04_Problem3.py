
l =["good", "bad", "boy"]

with open("read.txt","r") as file:
    content = file.read()

for word in l:
    content = content.replace(word,"#" * len(word))

with open("read.txt", "w") as file:
    file.write(content)
