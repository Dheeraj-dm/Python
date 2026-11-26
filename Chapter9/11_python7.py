# with open("log.txt", "r") as f:
#     content = f.read()

# if("python" in content):
#     print("Yes")
# else:
#     print("false")


with open("log.txt", "r") as f:
    lines = f.readlines()

line_no = 1

for line in lines:
    if("python" in line):
        print(f"yes in line no: {line_no}")
        break
    line_no += 1
else:
    print("no")
