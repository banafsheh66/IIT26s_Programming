import calculator


def showOptions():
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")
    return None


def askChoice():
    choice = int(input("Your choice: "))
    return choice


def askValue(PPrompt):
    value = float(input(PPrompt))
    return value


def main():
    print("Program starting.")

    while True:
        showOptions()
        choice = askChoice()

        if choice == 1:
            a = askValue("Insert first addend value: ")
            b = askValue("Insert second addend value: ")
            result = calculator.add(a, b)
            print("{} + {} = {}".format(a, b, result))

        elif choice == 2:
            a = askValue("Insert minuend value: ")
            b = askValue("Insert subtrahend value: ")
            result = calculator.subtract(a, b)
            print("{} - {} = {}".format(a, b, result))

        elif choice == 3:
            a = askValue("Insert multiplicand value: ")
            b = askValue("Insert multiplier value: ")
            result = calculator.multiply(a, b)
            print("{} * {} = {}".format(a, b, result))

        elif choice == 4:
            a = askValue("Insert dividend value: ")
            b = askValue("Insert divisor value: ")
            result = calculator.divide(a, b)
            print("{} / {} = {}".format(a, b, result))

        elif choice == 0:
            print("Exiting program.")
            break

        else:
            print("Unknown option!")

        print()

    print()
    print("Program ending.")
    return None


main()