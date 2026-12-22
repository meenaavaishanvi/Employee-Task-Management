
class Employee:
    def __init__(self, emp_id, name, email, department):
        self.emp_id = emp_id
        self.name = name
        self.email = email
        self.department = department

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Department:", self.department)
emp1 = Employee(101, "Vaishnavi", "vaishnavi@gmail.com", "Software")

emp1.display()