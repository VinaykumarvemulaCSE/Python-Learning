# def greet():
#     print("Hello, welcome to Python")
# greet()

# def list_sum(numbers):
#     total = 0
#     for num in numbers:
#         total += num
#     return total
# print(list_sum([1, 2, 3, 4, 5]))

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(5))

# def find_largest(*args):
#     largest = args[0]
#     for num in args[1:]:
#         if num > largest:
#             largest = num
#     return largest
# print(find_largest(10, 25, 7, 42, 18))

def display_student(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
display_student(name="Vinay", age=20, course="Python", grade="A")

# def count_vowels(text):
#     vowels = "aeiouAEIOU"
#     count = 0
#     for ch in text:
#         if ch in vowels:
#             count += 1
#     return count

# print(count_vowels("Hello Python"))