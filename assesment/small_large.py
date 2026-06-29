number =5831
large = 0
smallest =number%10
while (number!=0):
    digit=number%10
    if digit>large:
        large=digit
    if digit<smallest:
        smallest=digit    
    number=number//10
print(large)
print(smallest) 
