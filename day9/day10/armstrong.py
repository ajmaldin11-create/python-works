number= int(input("enter number"))
digit_count=0
number_copy=number
while (number!=0):
    digit=number%10
    digit_count +=1
    number=number//10
total=0
while(number_copy!=0):
    digit=number_copy%10
    exponent = digit ** digit_count
    total = exponent + total
    number_copy=number_copy//10
print(total)




 