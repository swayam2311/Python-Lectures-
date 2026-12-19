#Function definition
def hello():
    print("chl chl chl chl")

#Function call
hello()



def sum_numbers():
    a = int(input("Enter value of a: "))
    b = int(input("Enter value of b: "))
    return a + b

result = sum_numbers()
print("Sum =", result)

def sum(a, b=5):
    s = a +b 
    return s

ans = sum(5)
print(ans)


