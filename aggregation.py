class Employee():
    def __init__(self,name,role):
        self.name = name
        self.role = role
class Department():
    def __init__(self,name):
        self.name = name
        self.employees = []
    def add_emps(self,emp):
        self.employees.append(emp)
    def remove_emps(self,emp):
        self.employees.remove(emp)
    def show(self):
        for emp in self.employees:
            print(emp)
Fas = Employee('Alice','Web developer')
sas = Employee('Justin','Data Analyst')
dep1 =Department('CIT')
dep2 = Department('BIT')
dep1.add_emps('Jack')
dep1.add_emps('Lace')
dep1.add_emps('Teks')
dep1.add_emps('Vejrang')
dep1.show()
        
class Employee:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    #def __repr__(self):
        #return f"Employee({self.name}, {self.role})"


class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []             # Aggregation: list of Employee objects

    def add_employee(self, emp):
        self.employees.append(emp)

    def remove_employee(self, emp):
        self.employees.remove(emp)

    def show(self):
        for emp in self.employees:
            print(f"  {emp.name} ({emp.role})")



alice = Employee("Alice", "Developer")
bob   = Employee("Bob", "Designer")
carol = Employee("Carol", "Developer")

# Aggregated into departments
dev_dept = Department("Engineering")
dev_dept.add_employee(alice)
dev_dept.add_employee(carol)

hr_dept = Department("HR")
hr_dept.add_employee(bob)

dev_dept.show()
hr_dept.show()

# Bob moves departments — he still exists!
hr_dept.remove_employee(bob)
dev_dept.add_employee(bob)

dev_dept.show()
            