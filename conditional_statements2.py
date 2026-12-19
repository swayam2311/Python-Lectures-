color = (input("enter your color: "))

match color:
    case "green":
        print ("GO")
    case "yellow":
        print ("Look")
    case "red":
        print ("Stop")
    case _:
        print ("Wrong color !")

