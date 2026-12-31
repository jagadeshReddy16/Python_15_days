'''### Welcoming input from user ##

name = input("Enter your name: ")

print("Welcome", name)

########################### Accepting numerical input  #########################

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2

print("The sum of", num1, "and", num2, "is:", result)'''

############################ Employee Salary Calculation ############################


emp_name = input("Enter Employee Name: ")

monthly_salary = float(input("Enter Monthly Salary: "))

bonus_percentage = float(input("Enter Bonus Percentage: "))

annual_salary = monthly_salary * 12

annual_bonus = annual_salary * (bonus_percentage /100)

total_annual_compensation = annual_salary + annual_bonus

print("Employee Name:", emp_name)
print("Annual Salary:", annual_salary)
print("Annual Bonus:", annual_bonus)
print("Total Annual Compensation:", total_annual_compensation)
print("Thank you for using the Employee Salary Calculator!")
