class Emplyoee:
    salary = 120000
    language = "py"

    def __init__(self,salary,name,language): #dunder method which is automatically called
        self.salary = salary
        self.name = name
        self.language = language
        print("Hello how are you")


dheeraj = Emplyoee(1300000,"dheeraj","java")
print(dheeraj.salary,dheeraj.name,dheeraj.language)
