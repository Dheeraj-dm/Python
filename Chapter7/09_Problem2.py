l = ["Harry","Sohan","Sachin","Rahul"]

N = input("Enter name")#by me
l.append(N)

for name in l:
    if(name.startswith("S")):
        print("Hello",name)