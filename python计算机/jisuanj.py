def add(num1, num2):
   #加法
    return num1 + num2


def subtract(num1, num2):
    """减法"""
    return num1 - num2


def multiply(num1, num2):
    """乘法"""
    return num1 * num2


def divide(num1, num2):
    """除法，处理除零错误"""
    if num2 == 0:
        return "Error: Division by zero is not allowed!"
    return num1 / num2


def show_menu():
    print("\n===== Simple Calculator =====")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("q. Quit program")
    print("=============================")


def main():
    while True:
        show_menu()
        choice = input("Please select an option(1/2/3/4/q): ")

        # 退出程序
        if choice.lower() == "q":
            print("Exiting calculator. Goodbye!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Please choose 1‑4 or q to quit.")
            continue

        # 获取数字，捕获非数字输入
        try:
            n1 = float(input("Enter first number: "))
            n2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
            continue

        result = None
        if choice == "1":
            result = add(n1, n2)
        elif choice == "2":
            result = subtract(n1, n2)
        elif choice == "3":
            result = multiply(n1, n2)
        elif choice == "4":
            result = divide(n1, n2)

        print(f"Result = {result}")


if __name__ == "__main__":
    main()
