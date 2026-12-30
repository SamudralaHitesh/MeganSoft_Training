# vehicles = ["Car", "Bike", "Bus", "Truck"]
# distances=[100,45,34,67]

# my_iterator = iter(vehicles)

# print(my_iterator)


# print(next(my_iterator))
# print(next(my_iterator))
# print(next(my_iterator))
# print(next(my_iterator))


# print(my_iterator.__iter__())




# for index, vehicle in enumerate(vehicles):
#     print(index, vehicle)



# for vehicle, distance in zip(vehicles, distances):
#     print(vehicle, distance)



# updated_distances = map(lambda x: x * 2, distances)
# for distances in updated_distances:
#     print(distances)


# vehicles = ["Car", "Bike", "Bus", "Truck"]
# distances = [100, 45, 34, 67]


# sorted_distances = sorted(distances)

# print(sorted_distances)



import sys

# Store customer delivery orders
orders = ["Order 101", "Order 102", "Order 103", "Order 104"]

# Convert the list into an iterator
order_iterator = iter(orders)

# Check memory size
print("List Memory:", sys.getsizeof(orders), "bytes")
print("Iterator Memory:", sys.getsizeof(order_iterator), "bytes")

# Process orders one by one using for loop
for order in order_iterator:
    print("Processing:", order)
    