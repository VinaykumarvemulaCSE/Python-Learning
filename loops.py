for i in range(1, 6):
    print(i)
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)

for i in range(2, 11, 2):
    print(i)

fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print("I like", fruit)

for letter in "Python":
    print(letter)

count = 1
while count <= 5:
    print(count)
    count += 1
print("Loop finished")

total = 0
n = 1
while n <= 10:
    total += n
    n += 1
print("Sum is", total)

for i in range(1, 10):
    if i == 5:
        break
    print(i)

for i in range(1, 11):
    if i % 2 != 0:
        continue
    print(i)

for i in range(1, 4):
    if i == 2:
        pass
    print(i)#only upto index two
#normal one
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
#table format
for i in range(1, 4):
    for j in range(1, 4):
        print(i, "x", j, "=", i * j)