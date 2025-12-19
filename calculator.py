# Python Calculator
def calculate(operator, num1, num2):
    if operator == "+":
        result = num1 + num2
        return round(result, 3)
    elif operator == "-":
        result = num1 - num2
        return round(result, 3)
    elif operator == "*":
        result = num1 * num2
        return round(result, 3)
    elif operator == "/":
        if num2 == 0:
            return "Error: division by zero"
        else:
            result = num1 / num2
            return round(result, 3)
    else:
        return f"{operator} is not a valid operator"


def main():
    operator = input("Enter an operator (+ - * /): ").strip()

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = calculate(operator, num1, num2)
    print(f"{num1} {operator} {num2} = {result}")

if __name__ == "__main__":
    main()

