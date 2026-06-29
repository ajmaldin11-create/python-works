n=58965
largest=0
second=0
while n!=0:
    digit=n%10
    if digit>largest:
        second=largest
        largest=digit
    elif digit>second and digit!=largest:
        second=digit
    n=n//10
print(second)##
##
