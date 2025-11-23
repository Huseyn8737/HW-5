from calculator import add, subtract, multiply, divide

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
op = input("Choose an operation (+, -, *, /): ")

if op == '+':
    print("Result: ",add(a, b))
elif op == '-':
    print("Result: ",subtract(a, b))
elif op == '*':
    print("Result: ",multiply(a, b))
elif op == '/':
    print("Result: ",divide(a, b))
else:
    print("Invalid operation!")