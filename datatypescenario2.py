#Hitesh is developing a digital banking application. The application needs to process account numbers and understand their binary representation and storage format.

account_number = 25

# Find how many bits are required to represent the account number
print(account_number.bit_length())

# Count the number of 1s in the binary representation
print(account_number.bit_count())


# Represent the account number as a numerator and denominator
print(account_number.as_integer_ratio())





#2.strings 

name = "  hitesh samudrala  "

print(name.upper())          # Convert to uppercase
print(name.lower())          # Convert to lowercase
print(name.title())          # Convert to title case
print(name.capitalize())     # Capitalize first letter
print(name.swapcase())       # Swap uppercase and lowercase
print(name.strip())          # Remove spaces from both sides
print(name.replace("hitesh", "Hitesh")) # Replace a word
print(name.split())          # Split string into a list
print(name.find("sam"))      # Find substring position
print(name.count("a"))       # Count occurrences
print(name.startswith("  hi")) # Check starting characters
print(name.endswith("  "))   # Check ending characters




#3.float


price = 125.75

print(price.is_integer())       # Check whether float has no decimal part
print(price.as_integer_ratio()) # Convert float into numerator and denominator
print(price.hex())              # Convert float into hexadecimal representation
print(price.is_integer())       # Check whether value is a whole number