def digit_count(text):
    count = 0
    for ch in text:
        if ch.isdigit():
            count+=1
    return count    
print(digit_count("9061384771"))