# main.py
from inputs import get_numbers
from calculator import add_and_print

def main():
    while True:
        num1, num2 = get_numbers()
        add_and_print(num1, num2)
        again = input("Do you want to add more numbers? (yes/no): ").strip().lower()
        if again in ("n", "no"):
            print("Goodbye!")
            break
        print()

if __name__ == "__main__":
    main()