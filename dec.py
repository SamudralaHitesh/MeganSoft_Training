# def make_greeter(greeting_word):      # Outer function (packs the lunchbox)
#     def say_hi(name):                 # Inner function (carries the lunchbox)
#         print(f"{greeting_word}, {name}!")
#     return say_hi                     # Returns the inner function
 
# morning_hi = make_greeter("Good morning")
# evening_hi = make_greeter("Good evening")

# morning_hi("Prasanna")   # Good morning, Prasanna!
# evening_hi("Harshitha")  # Good evening, Harshitha!





# Decorator function that accepts another function as an argument
def weather_decorator(original_func):

    # Inner function (wrapper) adds extra functionality
    def wrapper():

        # Executes before the original function
        print("Weather checking started")

        # Calls and executes the original weather function
        original_func()

        # Executes after the original function
        print("Weather report generated")

    # Returns the wrapper function
    return wrapper


# Original function to display weather information
def weather_report():

    print("Today's temperature is 32°C")
    print("Weather: Sunny")


# Passes weather_report as an argument to the decorator
# The decorator returns wrapper and replaces weather_report
weather_report = weather_decorator(weather_report)


# Calls the wrapper function
weather_report()