marks = [99, 100, 50, 70, 88]

print(marks[2])
print(len(marks))

marks.append(44)
print(marks)

marks.insert(3, 77)
print(marks)

marks.sort()
print(marks)

marks.reverse()
print(marks)

nums = [1, 2 , 3 , 10]

idx = 0
x = 3

for val in nums:
    if val == x:
        print(f"{x} is found at index {idx}")
        break
    idx += 1
