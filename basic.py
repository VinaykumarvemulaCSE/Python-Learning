name = "Vinay"          
age = 20                
height = 5.9            
is_stu= True       
print(name)             
print(age)              
print(height)          
print(is_stu)       
print(type(name))       
print(type(age))        
print(type(height))     
print(type(is_stu)) 



username = input("Enter your name: ")
print("Hello,", username)          
city = "nalgonda"
print("I live in", city) 
print(f"My name is {name} and I am {age} years old.")
      
whole = 10
print(float(whole))                
value = 99
print(str(value) + "!")           
userage = int(input("Enter your age: "))
print("Next year you will be", userage + 1)

a = 10
b = 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= 10)
print(a <= 5)

print(True and False)
print(True or False)
print(not True)

marks = int(input("Enter marks :"))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

num = 7
if num % 2 == 0:
    print(num, "is even")
else:
    print(num, "is odd")