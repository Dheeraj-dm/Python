def greet(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>c and b>a):
        return b
    elif(c>a and c>b):
        return c

a = 1
b = 2
c = 3

print(f"biggest number is:{greet(a,b,c)}")