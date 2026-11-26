
def star(n):
    if(n==0):
        return  #return also use to stop function call
    print("*" * n)
    star(n-1)

star(5)