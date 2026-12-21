# 1.for loops a block of code is executed repeatedly in sequence

prices = [500, 1200, 800, 300]

total = 0


for price in prices:
    total = total + price

print("Total Bill:", total)

# 2
students = ["Hitesh", "Rahul", "Arjun", "Kiran", "Sai"]

for student in students:
    print(student, "is present")


# 3 
heart_rates = [75, 82, 90, 68, 105]

for rate in heart_rates:
    if rate > 100:
        print(rate, "- High heart rate")
    else:
        print(rate, "- Normal reading")


# 4.
platforms = [1, 3, 2, 5, 4]

for platform in platforms:
    print("Train assigned to platform:", platform)




# 5.
passwords = ["hello123", "abc", "python2026", "test"]

for password in passwords:
    if len(password) < 8:
        print(password, "- Weak password")
    else:
        print(password, "- Acceptable length")




 # 1.while loop block of code executes repeatedly as long as condition true

battery = 20

while battery <= 100:
    print("Battery:", battery, "%")
    battery = battery + 20       


# 2.
water = 0

while water < 100:
    water = water + 20
    print("Water level:", water, "litres")



# 3.

available_slots = 5

while available_slots > 0:
    print("Parking available:", available_slots)
    available_slots = available_slots - 1

print("Parking is full")


# 4.
savings = 0

while savings < 500:
    savings = savings + 100
    print("Total savings:", savings)

print("Target reached")



