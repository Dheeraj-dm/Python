
Marks=[]

#We cant use input() direct like this because of strings that why we use int(input())

M1 = int(input("Enter marks"))
Marks.append(M1)
M2 = int(input("Enter marks"))
Marks.append(M2)
M3 = int(input("Enter marks"))
Marks.append(M3)
M4 = int(input("Enter marks"))
Marks.append(M4)
M5 = int(input("Enter marks"))
Marks.append(M5)
M6 = int(input("Enter marks"))
Marks.append(M6)
Marks.sort()
print(Marks)

#print(Marks.sorted()) //Eror in this line  