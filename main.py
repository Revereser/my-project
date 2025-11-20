def hello(name):
    return f"Hello, {name}!"

def main():
    print("Hello, World!")
    name = input("What's your name? ")
    print(hello(name))

if __name__ == "__main__":
    main()