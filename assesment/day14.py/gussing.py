import random
db_num=random.randint(1,10)
attempt_count=0

while(True):
    if attempt_count==3:
        print ("failed")
        break
    attempt_count=attempt_count+1
    number=int(input("enter a number"))
    if number==db_num:
        print("won")
        break
    print("try again")

