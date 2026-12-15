########################################################
# Task A10_T3
# Developer Banafsheh Bakhtiari Ramezani
# Date 2026-12-14
########################################################

import sys


def readValues(PFilename: str, PValues: list[int]) -> None:

    file = open(PFilename, "r", encoding="UTF-8")

    for line in file:
        line = line.strip()

        if line != "":
            PValues.append(int(line))

    file.close()

    return None


def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:

    n = len(PValues)

    for i in range(n - 1):

        for j in range(n - i - 1):

            if PAsc == True:

                if PValues[j] > PValues[j + 1]:

                    temp = PValues[j]
                    PValues[j] = PValues[j + 1]
                    PValues[j + 1] = temp

            else:

                if PValues[j] < PValues[j + 1]:

                    temp = PValues[j]
                    PValues[j] = PValues[j + 1]
                    PValues[j + 1] = temp

    return None


def displayValues(PValues: list[int]) -> None:

    text = []

    for number in PValues:
        text.append(str(number))

    print(", ".join(text))

    return None


def main() -> None:

    Values: list[int] = []

    print("Program starting.")

    if len(sys.argv) == 2:

        filename = sys.argv[1]
        print(f"The filename '{filename}' was passed via CLI.")

    else:

        filename = input("Insert filename: ")

    readValues(filename, Values)

    print(f"Raw '{filename}' -> ", end="")
    displayValues(Values)

    bubbleSort(Values)

    print(f"Ascending '{filename}' -> ", end="")
    displayValues(Values)

    bubbleSort(Values, False)

    print(f"Descending '{filename}' -> ", end="")
    displayValues(Values)

    Values.clear()

    print("Program ending.")

    return None


if __name__ == "__main__":
    main()