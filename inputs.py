def get_numbers():
    """Ask user for two integers and return them."""
    while True:
        try:
            num1 = int(input("Enter the first number: "))
            num2 = int(input("Enter the second number: "))
            return num1, num2
        except ValueError:
            print("Invalid input. Please enter whole numbers.")

if __name__ == "__main__":
    a, b = get_numbers()
    print("Got:", a, b)