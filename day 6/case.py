day = input("enter day:...")
match day:
    case "s":print("sunday")
    case "m":print("monday")
    case "t":print("tuesday")
    case "w":print("wednesday")
    case _: print("invalid")