#taking employee input
name=input("enter your name: ")
print(type(name))
employee_id=int(input("enter your employee ID: "))
print(type(employee_id))
salary=float(input("enter your salary: "))
print(type(salary))
department=input("enter your department: ")
print(type(department))
active=input("is employee active? (yes/no): ")
print(type(active))
is_active =bool(active)  
print(type(is_active))
is_active= active=="yes"

#printing employee details
print("\n====EMPLOYEE DETAILS====") 
print("\nEmployee name:",name)
print("Employee ID:",employee_id)
print("Salary:",salary)
print("Department:",department)
print("Active:",is_active)
