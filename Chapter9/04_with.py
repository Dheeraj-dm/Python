f = open("file.txt")
print(f.read())
f.close()

# we can do this work without closing file using with statement

with open("file.txt") as f:
    print(f.read())

    


