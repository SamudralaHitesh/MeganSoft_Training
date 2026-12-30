import copy

cart1 = ["Apple", ["Milk", "Bread"]]

cart2 = copy.copy(cart1)

cart2.append("Rice")
cart2[1].append("Eggs")

print("Original Cart:", cart1)
print("Copied Cart:", cart2)