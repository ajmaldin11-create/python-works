num = int (input("enter  a num..."))
digit_count = 0
number_copy=num
while (num!=0):
    digit = num%10
    digit_count+=1
    num = num//10
total = 0
while (number_copy!=0):
    digit = number_copy%10
    exponent = digit**digit_count
    total = exponent + total 
    number_copy = number_copy//10
print(total)