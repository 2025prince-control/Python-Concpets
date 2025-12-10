class Employee:
    def __init__(self,name , empid):
        self.name = name
        self.empid = empid
    

    def show_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.empid)


class manager(Employee):
    def __init__(self, name, empid, department):
        super().__init__(name, empid)
        self.department = department

    def display_info(self):
        super().show_details()
        print("Department:", self.department)
        
        print("---------------------------")




class developers(Employee):
    def __init__(self, name, empid, project):
        super().__init__(name, empid)
        self.project = project

    def display_info(self):
        super().show_details()
        print("Project:", self.project)
       
        print("---------------------------")



class interns(Employee):
    def __init__(self, name, empid, duration):
        super().__init__(name, empid)
        self.duration = duration

    def display_info(self):
        super().show_details()
        print("Internship Duration:", self.duration, "months")

        print("---------------------------")

    
# Creating instances of manager, developer, and intern
m1 = manager("prince", 1, "HR")
m1.display_info()
d1 = developers("harish", 72, "Project X")
d1.display_info()
i1 = interns("intern", 87, 6)
i1.display_info()


