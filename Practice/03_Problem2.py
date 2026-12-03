with open("read.txt", "r") as file:
    text = file.read()
    
text = text.replace("donkey","#######")

with open("read.txt", "w") as file:
    file.write(text)
    