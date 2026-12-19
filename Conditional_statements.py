#Conditional statements are if , elif and else

age = int(input("enter your age:"))

if (age < 13):
    print("Child")

elif (age >= 13 and age < 18):
    print("Teenager")

else:
    print("Adult")

number = int(input("enter your number:"))

if (number % 5 == 0):
    print("Correct")

else:
    print("Wrong")

number = int(input("enter your number:"))

if (number % 2 == 0):
    print("Even")

else:
    print("Odd")
