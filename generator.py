#A Generator in Python is a special type of function that returns values one by one instead of returning all values at once.




def numbers():
    yield 10
    yield 20
    yield 30
result=numbers()

print(next(result))
print(next(result))
print(next(result))





def transaction_history():

    transactions = [
        "Withdraw: 2000",
        "Deposit: 5000",
        "Withdraw: 1000",
        "Deposit: 3000",
        "Withdraw: 500"
    ]

    for transaction in transactions:
        yield transaction


my_generator = transaction_history()

print(next(my_generator))
print(next(my_generator))
print(next(my_generator))
print(next(my_generator))
print(next(my_generator))






def electricity_readings():

    readings = [120, 135, 150, 165, 180]

    for reading in readings:
        yield reading


my_generator = electricity_readings()

print("Electricity Meter Readings:")

print(next(my_generator))
print(next(my_generator))
print(next(my_generator))
print(next(my_generator))
print(next(my_generator))