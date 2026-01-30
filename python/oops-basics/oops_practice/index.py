class Employee:
    employee_count = 0
    company= "abc"

    def __init__(self, name, salary):
        Employee.employee_count+=1
        self.name = name
        self.salary = salary
        self._department = "Engineering" #protected variable

        #private variable
        self.__project = "Maintainance work for social behavious system application"

    #private method
    def __project_change(self):
        self.__project = "AI Assitance deployment workflow Design"
        

    def get_project_name(self):
        return self.__project

    # protected method     
    def _internal_function(self):
        return "Internal Use"


    def get_details(self):
        print(f"{self.name} earns {self.salary}")

    @classmethod
    def get_employee__count(cls):
        return cls.employee_count

    @staticmethod
    def is_valid_salary(salary):
        return salary > 0
    

emp1 = Employee("karan", 35000)
emp2 = Employee("Tanish", 55000)
print(emp1.get_details())
print(emp2.get_details())
print(Employee.is_valid_salary(2000))
print(Employee.get_employee__count())
print(emp1._internal_function())
print(emp1._department)
# Python will not stop you from accessing it. It's like a sign that don't use these but technically these can be used of you are not following python conventions

print(emp1.get_project_name())






    
