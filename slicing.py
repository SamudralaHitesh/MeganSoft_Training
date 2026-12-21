#Hitesh is working on an AI-based weather monitoring system. He receives weather station codes and wants to extract different parts of the code using Python slicing.


# Weather station code
station = "HYD20261221"

# Extract characters using start and stop
print(station[0:3])
print(station[3:7])
print(station[7:10])

# Extract from the beginning
print(station[:3])
print(station[:7])

# Extract until the end
print(station[3:])
print(station[7:])

# Extract the complete station code
print(station[:])

# Negative indexing
print(station[-1])
print(station[-2])
print(station[:-2])

# Step slicing
print(station[::1])
print(station[::2])
print(station[::3])

# Reverse slicing
print(station[::-1])
print(station[::-2])

# Start, stop and step
print(station[0:7:2])
print(station[3:10:2])
print(station[0:10:3])