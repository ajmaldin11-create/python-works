def min_digit (num):
    result=num%10
    while (num!=0):
        digit = num%10
        if digit<result:
            result=digit
        num = num//10
    return result
print(min_digit(123))        
