########################################################
# Task A10_T4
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


def merge(PLeft: list[int], PRight: list[int],
          PMerge: list[int], PAsc: bool = True) -> None:

    i = 0
    j = 0

    PMerge.clear()

    while i < len(PLeft) and j < len(PRight):

        if PAsc == True:
            condition = PLeft[i] <= PRight[j]
        else:
            condition = PLeft[i] >= PRight[j]

        if condition:
            PMerge.append(PLeft[i])
            i = i + 1
        else:
            PMerge.append(PRight[j])
            j = j + 1

    while i < len(PLeft):
        PMerge.append(PLeft[i])
        i = i + 1

    while j < len(PRight):
        PMerge.append(PRight[j])
        j = j + 1

    return None


def mergeSort(PValues: list[int], PAsc: bool = True) -> None:

    if len(PValues) <= 1:
        return None

    mid = len(PValues) // 2

    left = PValues[:mid]
    right = PValues[mid:]

    mergeSort(left, PAsc)
    mergeSort(right, PAsc)

    merge(left, right, PValues, PAsc)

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

    mergeSort(Values)

    print(f"Ascending '{filename}' -> ", end="")
    displayValues(Values)

    mergeSort(Values, False)

    print(f"Descending '{filename}' -> ", end="")
    displayValues(Values)

    Values.clear()

    print("Program ending.")

    return None


if __name__ == "__main__":
    main()