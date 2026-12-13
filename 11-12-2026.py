
class Student:
    college = "ABC College"
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("College:", Student.college)
    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college
    @staticmethod
    def is_passed(marks):
        return marks >= 40
s1 = Student("Vinay", 101, 90)
s2 = Student("Rahul", 102, 35)
s3 = Student("Arjun", 103, 95)
s1.display()
s2.display()
s3.display()
Student.change_college("XYZ College")
print("After Changing College")
s1.display()
s2.display()
s3.display()