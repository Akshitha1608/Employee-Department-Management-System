
class Employee:

    def __init__(self, emp_id, name, department, salary):
        self.__emp_id = emp_id
        self.__name = name
        self.__department = department
        self.__salary = salary

    def display_info(self):
        print("Employee ID:", self.__emp_id)
        print("Employee Name:", self.__name)
        print("Department:", self.__department)
        print("Salary:", self.__salary)

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary >= 0:
            self.__salary = new_salary
            print("Salary updated successfully!")
        else:
            print("Salary cannot be negative!")

    def calculate_annual_salary(self):
        return self.__salary * 12

    def display_department(self):
        print("Department:", self.__department)


class Developer(Employee):

    def __init__(self, emp_id, name, department, salary, language, project):
        super().__init__(emp_id, name, department, salary)
        self.language = language
        self.project = project

    def display_info(self):
        super().display_info()
        print("Programming Language:", self.language)
        print("Project Name:", self.project)


class Tester(Employee):

    def __init__(self, emp_id, name, department, salary, tool, testing_type):
        super().__init__(emp_id, name, department, salary)
        self.tool = tool
        self.testing_type = testing_type

    def display_info(self):
        super().display_info()
        print("Testing Tool:", self.tool)
        print("Testing Type:", self.testing_type)


class Manager(Employee):

    def __init__(self, emp_id, name, department, salary, team_size, project):
        super().__init__(emp_id, name, department, salary)
        self.team_size = team_size
        self.project = project

    def display_info(self):
        super().display_info()
        print("Team Size:", self.team_size)
        print("Project Name:", self.project)


developer1 = Developer(101, "Akshitha", "Development", 25000, "Python", "Employee Management System")

tester1 = Tester(102, "Divya", "Testing", 35000, "Selenium", "Manual Testing")

manager1 = Manager(103, "Ankitha", "Management", 60000, 5, "Inventory Management System")


print("\n - Developer Details -")
developer1.display_info()

print("\n - Tester Details - ")
tester1.display_info()

print("\n - Manager Details -")
manager1.display_info()


print("\n - Updating Salary -")

developer1.set_salary(35000)
tester1.set_salary(40000)
manager1.set_salary(60000)


print("\n - Updated Salaries -")

print("Developer Salary:", developer1.get_salary())
print("Tester Salary:", tester1.get_salary())
print("Manager Salary:", manager1.get_salary())


print("\n - Annual Salary -")

print("Developer Annual Salary:", developer1.calculate_annual_salary())

print("Tester Annual Salary:", tester1.calculate_annual_salary())

print("Manager Annual Salary:", manager1.calculate_annual_salary())

