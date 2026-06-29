def alnum_count(text):
    count = 0
    for ch in text:
        if ch.isalnum():
            count+=1
    return count
print(alnum_count("hello world1234 "))