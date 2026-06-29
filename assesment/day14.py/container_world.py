note =  "ajmal"
magazine = "ajmalrashchipuajmaldin"
container_world = True
for ch in note :
    if magazine.find(ch)==-1:
        container_world = False
        break
print(container_world)    

