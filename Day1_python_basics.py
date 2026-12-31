print("Hello python world - Jagadesh Reddy")
print("Starting Python Programming")
print("My is to become FDE Engineer")

#### Printing numbers & calculations
print(100)
print("Addition numbers :",100 + 200)
print("Multiplication numbers :",100 * 5)
print("Division numbers :",100/2)

print("Text if we are giving in quotes :","100 + 300")
'''Explanation: Anything inside quotation marks is treated as text. 
      Without quotation marks, Python evaluates the numerical expression.'''


#### Print separator & end
print("python" ,"SQL", "Tableau" ,sep="|")

print("Hello", end=" ")
print("world")

##### Variables

## Variable_name = value

Employee_name = "Jagadesh_Reddy"
emp_id = 101
emp_salary = 50000
emp_department = "DataEngineering"


print("Employee Name :", Employee_name)
print("Employee ID :", emp_id)
print("Employee Salary :", emp_salary)
print("Employee Department :", emp_department)

################################### Data Types in Python ####################################
# 1. String
employee_name = "Jagadesh_Reddy"
# 2. Integer
employee_id = 101
# 3. Float
employee_salary = 50000.50
# 4. Boolean
employee_is_active = True
#5. List
employee_skills = ["Python", "SQL", "Tableau"]
# 6. Tuple
employee_projects = ("Project A", "Project B", "Project C")
#7. Dictionary
employee_details = {
    "name": "Jagadesh_Reddy",
    "id": 101,
    "salary": 50000.50,
    "is_active": True,
    "skills": ["Python", "SQL", "Tableau"],
    "projects": ("Project A", "Project B", "Project C")
}
#8. Set
employee_certifications = {"AWS", "Azure", "GCP"}
#9. NoneType
employee_manager = None
#10. Complex
employee_complex_number = 3 + 4j
#11. Bytes
employee_bytes = b"Jagadesh_Reddy"
#12. Bytearray
employee_bytearray = bytearray(b"Jagadesh_Reddy")

print("Employee Name :", employee_name)   
print("Employee ID :", employee_id)
print("Employee Salary :", employee_salary)
print("Employee is Active :", employee_is_active)
print("Employee Skills List:", employee_skills)
print("Employee Projects tuple:", employee_projects)
print("Employee Details Dictionary:", employee_details)
print("Employee Certifications :", employee_certifications)
print("Employee Manager NoneType:", employee_manager)
print("Employee Complex Number :", employee_complex_number)

################# Operators in Python  ######################
print("########### Operators in Python ############")
a=10
b=3

print("Addition :", a + b)
print("Subtraction :", a - b)
print("Multiplication :", a * b)
print("Division :", a / b)
print("Floor Division :", a // b)
print("Modulus :", a % b)

################ Comparison operators

print("########### Comparison operators ############")

print("Equal :", a == b)
print("Not Equal :", a != b)
print("Greater Than :", a > b)
print("Less Than :", a < b)
print("Greater Than or Equal :", a >= b)
print("Less Than or Equal :", a <= b)

