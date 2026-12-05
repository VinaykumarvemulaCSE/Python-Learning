fruits = {"apple", "banana", "mango", "apple"}
print(fruits)
fruits.add("orange")
print(fruits)
fruits.remove("banana")
print(fruits)
fruits.discard("grapes")
print(fruits)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)
print(a & b)
print(a - b)
print(a ^ b)
print(len(a))

for item in {10, 20, 30}:
    print(item)

student = {
    "name": "Vinay",
    "age": 20,
    "course": "B.Tech"
}
print(student)
print(student["name"])
print(student["age"]) 
print(student.get("course")) 
print(student.get("marks"))  
print(student.get("marks", 0))
student["marks"] = 88         
print(student["marks"])       
student["age"] = 21
print(student["age"])
student.pop("course")
print(student)       