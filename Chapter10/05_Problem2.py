class calculator:
    def __init__(self,n):
        self.n = n
        

    def square(self):
        print(f"{self.n*self.n}")

f = calculator(4)
f.square()