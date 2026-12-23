#1.args* *args allows a function to accept multiple positional arguments. Python stores these arguments in a tuple.


def addition(*args):
    total = 0

    for num in args:
        total = total + num

    return total

print(addition(10, 20))
print(addition(10, 20, 30))
print(addition(10, 20, 30, 40))




#2.**kwargs allows a function to accept multiple keyword arguments. Python stores these arguments in a dictionary.


def student(**kwargs):
    print(kwargs)

student(name="Hitesh", age=21, course="Python", city="Hyderabad")




# 3
student = {
    "name": "Hitesh",
    "age": 21,
    "branch": "CSE",
    "college": "KMIT"
}

print(student)
print(student["name"])

student["percentage"] = 85
student["age"] = 22

student.pop("branch")
print(student)
print(student)



def employee(name, *skills):
    print("Employee:", name)

    for skill in skills:
        print("Skill:", skill)

employee("Hitesh", "Python", "SQL", "Power BI", "AI")