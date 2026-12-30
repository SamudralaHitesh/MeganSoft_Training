# dict


# Common Inputs

employees = ["Hitesh", "Rahul", "Harsha", "Kiran", "Hari"]

salaries = [25000, 35000, 45000, 20000, 30000]

skills = ["Python", "SQL", "Java", "Python", "GenAI"]

attendance = [95, 80, 65, 90, 75]

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Phone"]

prices = [50000, 500, 1200, 15000, 25000]

departments = ["IT", "HR", "Sales"]

roles = ["Developer", "Tester"]


# 1. Employee and salary mapping
employee_salary = {employees[i]: salaries[i] for i in range(len(employees))}
print("Employee Salaries:", employee_salary)


# 2. Employees with salary above 25000
high_salary = {employees[i]: salaries[i] for i in range(len(employees)) if salaries[i] > 25000}
print("High Salary Employees:", high_salary)


# 3. Employee attendance status
attendance_status = {employees[i]: "Present" if attendance[i] >= 75 else "Absent" for i in range(len(employees))}
print("Attendance Status:", attendance_status)


# 4. Product and price mapping
product_prices = {products[i]: prices[i] for i in range(len(products))}
print("Product Prices:", product_prices)


# 5. Apply discount to product prices (10%)
discounted_prices = {products[i]: prices[i] * 0.90 for i in range(len(products))}
print("Discounted Prices:", discounted_prices)


# 6. Employee names and their name lengths
name_lengths = {name: len(name) for name in employees}
print("Name Lengths:", name_lengths)


# 7. Convert employee names into uppercase
uppercase_names = {name: name.upper() for name in employees}
print("Uppercase Names:", uppercase_names)


# 8. Categorize products using AND condition
premium_products = {products[i]: prices[i] for i in range(len(products)) if prices[i] >= 1000 and prices[i] <= 30000}
print("Premium Products:", premium_products)


# 9. Select products using OR condition
selected_products = {products[i]: prices[i] for i in range(len(products)) if products[i] == "Laptop" or products[i] == "Phone"}
print("Selected Products:", selected_products)


# 10. Create department-wise role availability
department_roles = {dept: {role: "Available" for role in roles} for dept in departments}
print("Department Roles:", department_roles)