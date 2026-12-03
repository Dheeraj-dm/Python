with open("poem.txt","r") as file:
    text = file.read()
if "Twinkle" in text.capitalize() :
    print("yes")
else:
    print("NO")
