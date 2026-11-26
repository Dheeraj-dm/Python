
P1 = "Make a lot money"
P2 = "buy now"
P3 = "Subscribe this"
P4 = "click this"

message = input("Enter Comments")

if((P1 in message) or (P2 in message) or (P3 in message) or (P4 in message)):
    print("SPAMMER")
   #We use in keyword here
else:
    print("not a spammer")