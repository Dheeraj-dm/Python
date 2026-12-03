'''
#READ FILE
file = open("read.txt", "r")
text = file.read()
# text = file.readline() #read one line from the the file
print(text)
file.close()

'''

# #WRITE FILE
# file = open("read.txt","w")
# file.write("Hello bdia mera yarr")
# file.close()

#WITH STATEMENT 
#Usefull for automatically opening and closing file

# with open("read.txt", "r") as file:
#     text = file.read()
# print(text)

with open("read.txt", "w") as file:
    text = file.write("Hello Uncle namashte") #file.write() also tell how many charcter are written in file
print(text)