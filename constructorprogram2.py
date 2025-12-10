class Student:
    def __init__(self, name, roll_no, m1, m2, m3):
        self.name = name
        self.roll_no = roll_no
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

        # Calculations
        self.total = m1 + m2 + m3
        self.avg = self.total / 3
        self.percentage = (self.total / 300) * 100   # assuming each subject is out of 100

    
        print("======= STUDENT REPORT =======")
        print(f"Name       : {self.name}")
        print(f"Roll No    : {self.roll_no}")
        print("------------------------------")
        print(f"Marks M1   : {self.m1}")
        print(f"Marks M2   : {self.m2}")
        print(f"Marks M3   : {self.m3}")
        print("------------------------------")
        print(f"Total Marks: {self.total}")
        print(f"Average    : {self.avg:.2f}")
        print(f"Percentage : {self.percentage:.2f}%")
        print("================================")

       
name = input("Enter Student Name: ")
roll_no = int(input("Enter Roll Number: "))
m1 = int(input("Enter Marks of M1: "))
m2 = int(input("Enter Marks of M2: "))
m3 = int(input("Enter Marks of M3: "))


# Example / Object
s1 = Student("name",roll_no, m1, m2, m3)




