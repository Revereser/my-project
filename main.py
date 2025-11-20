def hello(name):
    return f"Hello, {name}!"

def main():
    print("Hello, World!")
    name = input("What's your name? ")
    print(hello(name))

if __name__ == "__main__":
    main()

def calculator():
    print("Simple Calculator")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    if b != 0:
        print(f"{a} / {b} = {a / b}")
    else:
        print("Cannot divide by zero!")

# Обновляем main функцию:
def main():
    print("Choose mode:")
    print("1 - Hello")
    print("2 - Calculator")
    choice = input("Enter choice (1 or 2): ")
    
    if choice == "1":
        name = input("What's your name? ")
        print(hello(name))
    elif choice == "2":
        calculator()
    else:
        print("Invalid choice")
def goodbye(name):
    return f"Goodbye, {name}! Have a great day!"

# Обновляем main функцию (добавляем в варианты выбора):
def main():
    print("Choose mode:")
    print("1 - Hello")
    print("2 - Calculator") 
    print("3 - Goodbye")
    choice = input("Enter choice (1, 2 or 3): ")
    
    if choice == "1":
        name = input("What's your name? ")
        print(hello(name))
    elif choice == "2":
        calculator()
    elif choice == "3":
        name = input("What's your name? ")
        print(goodbye(name))
    else:
        print("Invalid choice")