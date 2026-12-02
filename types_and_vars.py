# types_and_vars.py

# Declare variables with different data types
name = "Billy"  # String
age = 58          # Integer
height = 1.78     # Float (5 ft 10 in converted to meters)

# Display an introduction using an f-string
print(f"Hello, my name is {name}. I am {age} years old and {height} meters tall.")

# Calculate age in 5 years using addition
future_age = age + 5
print(f"In 5 years, I will be {future_age} years old.")

# Calculate the area of a rectangle using multiplication
width = 5.5
rectangle_height = 2
area = width * rectangle_height
print(f"The area of a {width} x {rectangle_height} rectangle is {area}.")

# Demonstrate additional arithmetic operators
subtraction = age - 5
division = age / 2
remainder = age % 3

print(f"Age minus 5 is {subtraction}.")
print(f"Half my age is {division}.")
print(f"The remainder when my age is divided by 3 is {remainder}.")

# Demonstrate string concatenation and repetition
greeting = "Hello, " + name + "!"
print(greeting)
print("Python is fun! " * 2)