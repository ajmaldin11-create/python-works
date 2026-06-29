#121=121 
n =121
reverse =0
ncpy=n
while n!=0:
    digit=n%10
    reverse=reverse*10+digit

    n=n//10
if ncpy==reverse:
    print("palindrome")
else:
    print("no palindronme")    
print(reverse)