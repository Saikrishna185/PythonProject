def process(a, b):
    print(a / b)

try:
    process(10, "hello")
except ZeroDivisionError, NameError, ValueError, :
    print("Division by Zero, or NameError, ValueError")