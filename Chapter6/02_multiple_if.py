
#if else elif ladder

a = int(input("Enter your age")) #single input show type string

if(a%2==0):
    print("Even number") #can have multiple seprate if statement but

if(a>=18):
    print("You are eligible to vote")

elif(a<0):
    print("Plese enter valid number")

else:
    print("you are not eligible to vote")

print("End of the program")        