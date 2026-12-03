with open("read.txt", "r") as file:
    text = file.read()

if "python" in text:
    print("yeah")
else:
    print("NAh")