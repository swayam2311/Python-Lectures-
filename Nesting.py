username = (input("enter your username: "))
password = (input("enter your password: "))

if (username == "admin" and password == "pass"):
    print("Success")

else:
    if (username != "admin"):
        print ("Wrong username")
    else:
        print("Wrong password")
