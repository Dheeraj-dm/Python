import random

def game():
    print("you playing game")
    score = random.randint(1,60)

    with open("hiscore.txt","r") as file:
        hiscore = file.read()

    if(hiscore != ""):
        hiscore = int(hiscore)
    else:
        hiscore = 0

    print(f"your score is {score}")

    if(score>hiscore):
        with open("hiscore.txt", "w") as file:
            file.write(str(score))

    return score

game()


