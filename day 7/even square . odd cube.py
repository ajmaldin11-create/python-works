even_total=0
odd_total=0

for num in range(5,11):
    if num%2==0:
        even_total=even_total+num**2
    else:
        odd_total= odd_total+num**3
print ("sum of even", even_total )
print ("su of odd",odd_total)

