class Employee: #class
    language= "py"
    salary= 200000
    def getinfo(self):
        print(f"the salary is:{self.salary} and the language is:{self.language}")
    @staticmethod #decoration something
    def greet():
        print("Good morning")

dheeraj = Employee()
dheeraj.getinfo()
dheeraj.greet()
# Employee.getinfo(dheeraj) #this lne and upper line mean same
# dheeraj.name = "dheeraj" #instance object
# print(dheeraj.name,dheeraj.language,dheeraj.salary)