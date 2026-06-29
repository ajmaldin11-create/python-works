number= int(input("enter number"))
product = 1
sum = 0
while (number!=0):
    last_digit= number%10
    print(last_digit)
    number=number//10
    product = last_digit**2
    sum +=product
print(sum)
    
