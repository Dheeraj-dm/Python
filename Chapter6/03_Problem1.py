
a = int(input("Enter an number"))
b = int(input("Enter an number"))
c = int(input("Enter an number"))
d = int(input("Enter an number"))

if(a>b and b>c and c>d):
    print("a is greatest")

elif(b>a and b>c and b>d):
    print("B")

elif(c>a and c>b and c>d):
    print("c")

elif(d>a and d>b and d>c):
    print("d")

# else:
#     print("D is bigger")