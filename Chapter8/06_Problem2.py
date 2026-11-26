
# def f_to_c(f):
#     return 5*(f-32)/9

# f = int(input("Enter an number"))
# c = f_to_c(f)
# print(f"{round(c,2)}")


def temp(f):
    return 5*(f-32)/9

f = int(input("Enter number"))

c = temp(f)

print(f"{round(c,2)}")
        
