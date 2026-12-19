#while loop
count = 1
while count <= 5:
    print ("Hello World" ,count)
    count += 1


n = int(input("enter the num: "))

i = 0
while i <= 10:
    print (n * i)
    i += 1

#for loop
a = "hello"

#in is a membership operator

for var in a:
    print(var)



for i in range(5):
    print(i)


word = "artificial intelligence"

count = 0

for ch in word:
    if(ch == 'i'):
        count += 1

print("count of i =" ,count)

word = "artificial"

count = 0

for ch in  word:
    if(ch == 'a'or 
       ch == 'i'or
       ch == 'o'or
       ch == 'e'or
       ch == 'u'):
        count += 1

print("count of vowels =",count)

n = int(input("Enter value of n: "))

sum = 0

for i in range(1, n + 1):
    sum += i

print("Sum =", sum)