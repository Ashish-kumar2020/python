# DIfferent ways to import a module
# First - this will import all the methods of a module 
# import calculator

# Second - this will import only those method which we want to import
from calculator import add, multiply


# Defining functions

def greet(name):
    return f"Hello,{name}"

result = greet("Ashu")
print(result)

# Default parameters
def calculate_price(price,tax=10):
    return price + (price * tax / 100)

print(calculate_price(100))
print(calculate_price(100,200))

# Keyword arguments - Python lets you pass arguments by name.
def create_user(name,age,role):
    return {
        "name": name,
        "age": age,
        "role": role
    }
user = create_user(
    name="Ashish",
    age=26,
    role="developer"
)

print(user)

# *args and **kwargs
# *args: accepts multiple positional arguments.
# **kwargs: accepts multiple keyword arguments.

def calculate_sum(*numbers):
    return sum(numbers)

print(calculate_sum(10,20,30,60))

def create_config(**options):
    print(options)

create_config(mode="gpt", temperature=0.7)


# Module - it is simply a Python file conatining reusable code, such as function, variables and classes

res = add(30,40)
tes = multiply(30,40)
print(res,tes)

