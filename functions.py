def greet():
    print("Hello, welcome to Python!")
greet()
def greetperson(name):
    print("Hello,", name)

greetperson("Vinay")
greetperson("Ravi") 
def add(a, b):
    print("Sum is", a + b)
add(5, 3) 

def multiply(a, b):
    return a * b
result = multiply(4, 5)
print(result)

def minmax(numbers):
    return min(numbers), max(numbers)

low, high = minmax([4, 1, 9, 3])
print(low, high)

def power(base, exponent=2):
    return base ** exponent
print(power(5, 3))  
print(power(5))