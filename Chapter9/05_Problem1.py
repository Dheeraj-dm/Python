f = open("poem.txt")
c = f.read()
print(c)
if("Twinkle" in c):
    print("True")
else:
    print("False")