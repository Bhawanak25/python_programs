import random
target=random.randint(1,100)
while True:
    userchoice=input("Guess number or Quite(Q) : ")
    if(userchoice=="Q"):
        break
    userchoice=int(userchoice)
    if(userchoice==target):
        print("correct....")
        break
    elif(userchoice>target):
        print("Number is smaller...")
    elif(userchoice<target):
        print("Number is greater...")
    else:
        print("invalid number...")
print("---Game over---")