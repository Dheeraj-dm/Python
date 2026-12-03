# with open("read.txt", "r") as file:
#     text = file.readlines()

# line_no = 1

# for line in text:
#     if "python" in line:
#         print(f"pyhton in line",line_no)

#     line_no += 1 

with open("read.txt", "r") as file:
    text = file.readlines()

line_no = 1

for line in text:
    if "python" in line:
        print(f"yes python in line no:",line_no)
    
    line_no += 1 




