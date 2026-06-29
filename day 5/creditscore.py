score = int(input("enter score"))
if (score>800 and score<=850):
    print ("excellent")
elif (score>740 and score<=799):
    print("very good")
elif (score>670 and score<=739):
    print("good")
elif (score>580 and score<=669):
    print("fair")
elif (score>300 and score<=579):
    print("poor")
else:
    print("invalid")    