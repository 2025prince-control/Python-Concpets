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


while True:    
 print("Choose the role to create:")
 print("1. Manager")
 print("2. Developer")
 print("3. Intern")
 print("4. Exit")
 choice=input("Enter your choice (1/2/3): ")

 if choice=='1':
    name=input("Enter Manager's Name: ")
    empid=input("Enter Manager's Employee ID: ")
    department=input("Enter Manager's Department: ")
    m1 = manager(name, empid, department)
    m1.display_info()
 elif choice=='2':
    name=input("Enter Developer's Name: ")
    empid=input("Enter Developer's Employee ID: ")
    project=input("Enter Developer's Project: ")
    d1 = developers(name, empid, project)
    d1.display_info()
 elif choice=='3':
    name=input("Enter Intern's Name: ")
    empid=input("Enter Intern's Employee ID: ")
    duration=input("Enter Internship Duration (in months): ")
    i1 = interns(name, empid, duration)
    i1.display_info()
 elif choice=='4':
    print("Exiting the program.")
    break
 else:
    print("Invalid choice. Please select 1, 2, or 3.")
    
