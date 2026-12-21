# if conditions single stat

battery = 15

if battery < 20:
    print("Battery is low")




fuel = 5

if fuel < 10:
    print("Please refill petrol")




light_level = 20

if light_level < 30:
    print("Street lights turned ON")




temperature = 10

if temperature > 5:
    print("Check refrigerator cooling")




day = "Sunday"

if day == "Sunday":
    print("Today is a holiday. Don't go to office")





# if else

balance = 500
amount = 700

if balance >= amount:
    print("Payment successful")
else:
    print("Insufficient balance")




ticket_available = True

if ticket_available:
    print("Go to movie")
else:
    print("Go to office")





internet = True

if internet:
    print("Internet connected")
else:
    print("No internet connection")




work=True
if work:
    print("go to office")
else:
    print("will not go to office")








#elif if stat

weather = "Rainy"

if weather == "Sunny":
    print("Wear sunglasses")
elif weather == "Rainy":
    print("Carry an umbrella")
elif weather == "Cold":
    print("Wear a jacket")
else:
    print("Normal weather")





people = 8

if people <= 2:
    print("Allocate 2-seater table")
elif people <= 6:
    print("Allocate 6-seater table")
else:
    print("Allocate party hall")





status = "Preparing"

if status == "Placed":
    print("Order received")
elif status == "Preparing":
    print("Food is being prepared")
elif status == "Delivered":
    print("Order delivered")
else:
    print("Invalid order status")




distance = 15

if distance <= 5:
    print("Book an Auto")
elif distance <= 15:
    print("Book a Mini Cab")
else:
    print("Book a Sedan")




data_used = 85

if data_used < 50:
    print("Data usage is normal")
elif data_used < 90:
    print("Data usage is high")
else:
    print("Data limit almost reached")







# nested if if 1stcondition is true after that only check 2nd condition

ticket = True
passport = True

if ticket:
    if passport:
        print("Boarding allowed")
    else:
        print("Passport required")
else:
    print("Ticket required")







degree = True
experience = True

if degree:
    if experience:
        print("Eligible for interview")
    else:
        print("Experience required")
else:
    print("Degree required")





work = True
transport = False

if work:
    if transport:
        print("Go to office")
    else:
        print("Work from home")
else:
    print("Enjoy your holiday")





login = False
product_available = False

if login:
    if product_available:
        print("Place order")
    else:
        print("Product unavailable")
else:
    print("Please login first")




ticket = False
boarding_pass = True

if ticket:
    if boarding_pass:
        print("Board the flight")
    else:
        print("Boarding pass required")
else:
    print("Flight ticket required")







# multiple conditions

ticket = True
identity_card = True

if ticket and identity_card:
    print("Security entry allowed")
else:
    print("Entry denied")






email_login = False
phone_login = True

if email_login or phone_login:
    print("Login successful")
else:
    print("Login failed")




temperature = 32
person_present = True

if temperature > 100 and person_present:
    print("AC turned ON")
else:
    print("AC turned OFF")