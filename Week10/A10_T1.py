########################################################
# Task A10_T1
# Developer Banafsheh Bakhtiari Ramezani
# Date 2026-12-14
########################################################

def readFile(filename):
    numbers = []

    file = open(filename, "r", encoding="UTF-8")

    for line in file:
        line = line.strip()

        if line != "":
            numbers.append(line)

    file.close()

    return numbers


def displayVertical(numbers):
    print("# --- Vertically --- #")

    for number in numbers:
        print(number)

    print("# --- Vertically --- #")

    return None


def displayHorizontal(numbers):
    print("# --- Horizontally --- #")

    print(", ".join(numbers))

    print("# --- Horizontally --- #")

    return None


def main():
    print("Program starting.")

    filename = input("Insert filename: ")

    numbers = readFile(filename)

    displayVertical(numbers)
    displayHorizontal(numbers)

    print("Program ending.")

    return None


main()