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





# import copy

# cart1 = ["Mobile", ["Charger", "Headphones"]]

# cart2 = copy.copy(cart1)

# cart2.append("Laptop")
# cart2[1].append("USB Cable")
# cart2[1][0] = "Power Bank"
# cart2[1].sort()
# cart2.insert(0, "Tablet")
# #cart2.reverse()
# #cart2[1].clear()
# print("Original Cart:", cart1)
# print("Copied Cart:", cart2)