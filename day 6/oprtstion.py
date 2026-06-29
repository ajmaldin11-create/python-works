number1 = int(input("enter number"))
number2 = int(input("enter number"))
opertion = input("operation (+,-,*)")
match opertion:
    case "+": print(f"{number1} + {number2} = {number1+number2}")
    case "-": print(f"{number1} - {number2} = {number1-number2}")
    case "*": print(f"{number1} * {number2} = {number1*number2}")
    case _: print("invalid")
    