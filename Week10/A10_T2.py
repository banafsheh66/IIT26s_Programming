########################################################
# Task A10_T2
# Developer Banafsheh Bakhtiari Ramezani
# Date 2026-12-14
########################################################

def readValues(PFilename: str, PValues: list[int]) -> None:

    file = open(PFilename, "r", encoding="UTF-8")

    for line in file:
        line = line.strip()

        if line != "":
            PValues.append(int(line))

    file.close()

    return None


def sumOfValues(PValues: list[int]) -> int:

    Sum = 0

    for number in PValues:
        Sum = Sum + number

    return Sum


def productOfValues(PValues: list[int]) -> int:

    Product = 1

    for number in PValues:
        Product = Product * number

    return Product


def main() -> None:

    Values: list[int] = []

    print("Program starting.")

    filename = input("Insert filename: ")

    readValues(filename, Values)

    Sum = sumOfValues(Values)
    Product = productOfValues(Values)

    print("# --- Sum of numbers --- #")
    print(Sum)
    print("# --- Sum of numbers --- #")

    print("# --- Product of numbers --- #")
    print(Product)
    print("# --- Product of numbers --- #")

    Values.clear()

    print("Program ending.")

    return None


main()