even_total =0
odd_product=1
for num in range(10,20):
    if num%2==0:
        even_total = even_total+num
    else: 
        odd_product = odd_product*num    
print("even",even_total)
print("odd",odd_product) 
     
