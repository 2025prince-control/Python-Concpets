class parent:
    def __init__(self, name):
        self.name = name
        self.roll_no = None
        
    def show(self):
            print("Name:", self.name)   
            print("roll no:", self.roll_no)

class student(parent):
    def __init__(self, name, roll_no):
        super().__init__(name)
        super().__init__(roll_no)
        self.roll_no = roll_no

    def display(self):
        print("roll no:", self.roll_no)

s1 = student("Prince", 30)
s1.display()
print("\n")
p1 = parent("Tejas")
p1.show()
#p1.display()  --- IGNORE ---   