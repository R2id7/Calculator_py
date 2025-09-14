# Simple calculator
# By R2id7


def calculator():
    # 3 variables
    first_num = float(input('Enter the first number: '))
    operation = input('Chose your operation +,-,*,/ : ')
    second_num = float(input('Enter the second number: '))
    if operation == "+":
        print(first_num + second_num)
    if operation == "-":
        print(first_num - second_num)
    if operation == "*":
        print(first_num * second_num)
    if operation == "/":
        print(first_num / second_num)

# Main menu
def main_menu():
    while True:
        print("\n=== Simple calculator Menu ===")
        print("1. Calculator")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()
        elif choice == "0":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice, try again!")
main_menu()
# Run the script
if __name__ == "__main__":
    main_menu()