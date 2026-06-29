def alphabet_count(text):
 
 count=0
 for ch in text:
    if ch.isalpha():
        count+=1
 return count    
print(alphabet_count("ajmal din"))        
print(alphabet_count("fathima rasha"))        

