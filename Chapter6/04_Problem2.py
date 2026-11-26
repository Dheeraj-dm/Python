
Marks1 = int(input("Enter Marks 1: "))
Marks2 = int(input("Enter Marks 2: "))
Marks3 = int(input("Enter Marks 3: "))

total_percentage = 100 * ((Marks1 + Marks2 + Marks3)/300)

if(total_percentage >= 40 and Marks1 >= 33 and Marks2 >= 33 and Marks3 >= 33):
    print("passed",total_percentage)

else:
    print("Fail",total_percentage)