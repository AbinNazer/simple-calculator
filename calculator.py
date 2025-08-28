def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

if __name__ == "__main__":
    print("Simple Calculator")
    print("Choose operation: add, sub, mul, div")

    op = input("Enter operation: ").strip()
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if op == "add":
        print("Result:", add(a, b))
    elif op == "sub":
        print("Result:", sub(a, b))
    elif op == "mul":
        print("Result:", mul(a, b))
    elif op == "div":
        print("Result:", div(a, b))
    else:
        print("Invalid operation")

