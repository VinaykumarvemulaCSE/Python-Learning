# try:
#     a = 10
#     b = 0

#     print(a / b)

# except ZeroDivisionError:
#     print("Cannot divide by zero")


# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     print(a / b)

# except ValueError:
#     print("Please enter valid integers")

# except ZeroDivisionError:
#     print("Cannot divide by zero")


# try:
#     a = 10
#     b = 2

#     result = a / b

# except ZeroDivisionError:
#     print("Division error")

# else:
#     print("Result:", result)


# try:
#     a = 10
#     b = 0

#     print(a / b)

# except ZeroDivisionError:
#     print("Division error")

# finally:
#     print("Program execution completed")


def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount


try:
    print(withdraw(5000, 6000))

except ValueError as e:
    print(e)