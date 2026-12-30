import sys

# 1. Python version
print("Python Version:", sys.version)

# 2. Python version details
print("Version Info:", sys.version_info)
print("Major Version:", sys.version_info.major)
print("Minor Version:", sys.version_info.minor)

# 3. Operating system
print("Platform:", sys.platform)



# 6. Maximum integer index size
print("Maximum Size:", sys.maxsize)

# 7. Employee details
employees = ["Hitesh", "Rahul", "Shiva", "Ram"]

print("Employee List:", employees)

# 8. Check memory size
print("Employee List Memory:", sys.getsizeof(employees), "bytes")

# 9. Generator memory
employee_generator = (name for name in employees)

print("Generator Memory:", sys.getsizeof(employee_generator), "bytes")

# 10. Employee eligibility
age = 17

if age < 18:
    print("Not Eligible")
    sys.exit()

print("Eligible Employee")