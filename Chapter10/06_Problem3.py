from random import randint

class Train:

    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self,fro,to):
        print(f"Ticket is booked in trainNo{self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"train number {self.trainNo} running on line")

    def getFair(self,fro,to,):
        print(f"fair of train number{self.trainNo} is {randint(222,2222)}")

t = Train(12300)
t.book("rampur","shyampur")
t.getFair("rampur","delhi")