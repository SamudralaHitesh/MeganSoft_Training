#set

# Common Inputs

numbers = [10, 15, 20, 25, 30, 35, 40, 10, 20]

names = ["Hitesh", "Rahul", "Harsha", "Kiran", "Hari", "Hitesh"]

words = ["Python", "", "SQL", "Java", "Python", "GenAI"]

prices = [200, 400, 600, 800, 1000, 600]

emails = ["a@gmail.com", "b@yahoo.com", "c@gmail.com", "d@outlook.com"]

departments = ["sales", "HR", "IT", "sales", "hr"]

roles = ["Developer", "Tester"]


# 1. Extract unique numbers
unique = {num for num in numbers}
print("Unique Numbers:", unique)


# 2. Extract numbers greater than 20
greater = {num for num in numbers if num > 20}
print("Greater Numbers:", greater)


# 3. Convert names into lowercase
lowercase = {name.lower() for name in names}
print("Lowercase Names:", lowercase)


# 4. Extract prices between 400 and 800
filtered_prices = {price for price in prices if price >= 400 and price <= 800}
print("Filtered Prices:", filtered_prices)


# 5. Extract unique email domains
domains = {email.split("@")[1] for email in emails}
print("Email Domains:", domains)


# 6. Extract first letters of names
first_letters = {name[0] for name in names}
print("First Letters:", first_letters)


# 7. Extract numbers divisible by 5
divisible = {num for num in numbers if num % 5 == 0}
print("Divisible by 5:", divisible)


# 8. Extract unique words longer than 3 characters
long_words = {word for word in words if len(word) > 3}
print("Long Words:", long_words)


# 9. Convert departments into uppercase
uppercase = {dept.upper() for dept in departments}
print("Uppercase Departments:", uppercase)


# 10. Remove empty strings
non_empty = {word for word in words if word != ""}
print("Non Empty Words:", non_empty)


# 11. Categorize numbers using IF-ELSE
categories = {"Even" if num % 2 == 0 else "Odd" for num in numbers}
print("Categories:", categories)


# 12. Multiple conditions using AND
and_result = {num for num in numbers if num > 15 and num < 35}
print("AND Result:", and_result)


# 13. Multiple conditions using OR
or_result = {num for num in numbers if num == 10 or num == 40}
print("OR Result:", or_result)


# 14. Nested FOR loops
combinations = {(dept, role) for dept in departments for role in roles}
print("Department Roles:", combinations)