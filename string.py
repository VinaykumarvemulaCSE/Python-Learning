# text = "Python Programming"

# print(text[0])
# print(text[1])
# print(text[-1])
# print(text[0:6])
# print(text[7:])
# print(text[:6])
# print(text[::-1])

# name = "Vinay kumar"
# print(name.upper())
# print(name.lower())

# name="Vinnu"
# print(name.replace("u","yyy"))

sentence = "I love python"
print(sentence.replace("python", "coding"))
print(sentence.split())
print("-".join(["a", "b", "c"]))
print("python" in sentence)
print(sentence.endswith("thon"))

numbers = [10, 20, 30, 40, 50]
mixed = ["apple", 25, 3.5, True]
print(numbers[0])       
print(numbers[-1])     
print(numbers[1:4])     
print(numbers[::-1])   
numbers[1] = 200
print(numbers)  


nums = [3, 1, 4, 1, 5]
nums.append(9)
print(nums) 

nums.insert(1, 100)
print(nums)    

nums.remove(1)
print(nums)   

nums.pop()
print(nums)   
  
nums.sort()
print(nums)          
nums.reverse()
print(nums)  

print(len(nums))
print(max(nums))
print(min(nums))
print(sum(nums))

for item in [10, 20, 30]:
    print(item)

squares = []
for i in range(1, 6):
    squares.append(i * i)
print(squares)
