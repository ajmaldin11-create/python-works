number = int(input("enter num"))
count=0
while (number!=0):
    last_digit = number%10
    count +=1
    number = number//10
print (f"the count of the given number is..{count}")
