# The wrapper (decorator)

def add_banner(original_func):


    def wrapper():

        print("***** START *****")

        original_func()          # Runs greet()

        print("***** END *****")

    return wrapper

#@add_banner
def greet():

    print("Hello, team!") 
# Manually wrap greet

greet = add_banner(greet)

greet()
