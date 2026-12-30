import copy

student1 = {
    "name": "Hitesh",
    "marks": [85, 90, 75]
}

student2 = copy.copy(student1)

student2["name"] = "Rahul"
student2["marks"].append(95)

print("Original Student:", student1)
print("Copied Student:", student2)