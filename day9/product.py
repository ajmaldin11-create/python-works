number = int(input("enter number"))
product=1
while (number!=0):
    digit=number%10
    print(digit)
    number = number//10
    product *= digit
print(product)