number = int(input("enter number...:"))
if number%15==0:
    print(" ping")
elif number%5==0:
    print("pong")
elif number%3==0:
    print("ping pong")
else :
    print("invalid")