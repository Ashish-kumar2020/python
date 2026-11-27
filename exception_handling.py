# what is exceptions?
# An exception is an error that occurs while a program is executing and interrupts its normal flow.

number = 10
# result = number / 0
# print(result) #ZeroDivisionError: division by zero
# Python stops executing the remaining statements in that execution path because an exception was raised.


# try and except
try:
    number = 10
    result = number / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

print("Program continues")

# How does it work?
# 1. Python executes the code inside try.
# 2. If an exception occurs, Python looks for a matching except block.
# 3. If it finds one, that block executes.
# 4. Execution continues after the exception-handling structure.

# Handling Multiple exceptions
try:
    # number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Number cannot be zero")



# else and finally
try:
    result = 100 / 5

except ZeroDivisionError:
    print("Division failed")

else:
    print("Result:", result)

finally:
    print("Execution completed")

# Block	    When does it execute?
# try	    Executes the main operation
# except	Executes when a matching exception occurs
# else	    Executes when no exception occurs in try
# finally	 Executes whether an exception occurs or not

# finally is particularly useful for cleanup operations, such as closing resources.


# Stack Trace - it shows the sequence of function calls that led to the error.
# Read it from bottom to top to understand the failure.