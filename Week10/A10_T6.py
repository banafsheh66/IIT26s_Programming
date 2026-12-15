########################################################
# Task A10_T6
# Developer Banafsheh Bakhtiari Ramezani
# Date 2026-12-14
########################################################

import copy
import time
from typing import Callable


def readValues(PValues: list[int]) -> str:

    PValues.clear()

    filename = input("Insert dataset filename: ")

    file = open(filename, "r", encoding="UTF-8")

    for line in file:
        line = line.strip()

        if line != "":
            PValues.append(int(line))

    file.close()

    return filename


def bubbleSort(PNums: list[int]) -> list[int]:

    n = len(PNums)

    for i in range(n - 1):

        for j in range(n - i - 1):

            if PNums[j] > PNums[j + 1]:

                temp = PNums[j]
                PNums[j] = PNums[j + 1]
                PNums[j + 1] = temp

    return PNums


def quickSort(PNums: list[int]) -> list[int]:

    if len(PNums) <= 1:
        return PNums

    pivot = PNums[len(PNums) // 2]

    left = []
    middle = []
    right = []

    for number in PNums:

        if number < pivot:
            left.append(number)

        elif number == pivot:
            middle.append(number)

        else:
            right.append(number)

    return quickSort(left) + middle + quickSort(right)


def measureSortingTime(PSortingAlgorithm: Callable,
                       PArr: list[int]) -> int:

    StartTime = time.perf_counter_ns()

    PSortingAlgorithm(PArr)

    EndTime = time.perf_counter_ns()

    ElapsedTime = EndTime - StartTime

    return ElapsedTime


def saveResults(PResults: list[str]) -> None:

    filename = input("Insert results filename: ")

    file = open(filename, "w", encoding="UTF-8")

    for line in PResults:
        file.write(line + "\n")

    file.close()

    return None


def menu() -> None:

    print("Options:")
    print("1 - Read dataset values")
    print("2 - Measure speeds")
    print("3 - Save results")
    print("0 - Exit")

    return None


def main() -> None:

    Values: list[int] = []
    Results: list[str] = []

    filename = ""

    print("Program starting.")

    while True:

        menu()

        choice = input("Your choice: ")

        if choice == "1":

            Results.clear()
            filename = readValues(Values)

        elif choice == "2":

            if len(Values) == 0:
                print("Read dataset values first.")

            else:

                BuiltinSortedTimeNs = measureSortingTime(
                    sorted, copy.deepcopy(Values))

                BubbleSortTimeNs = measureSortingTime(
                    bubbleSort, copy.deepcopy(Values))

                QuickSortTimeNs = measureSortingTime(
                    quickSort, copy.deepcopy(Values))

                Results.clear()

                Results.append(
                    f"Measured speeds for dataset '{filename}':")

                Results.append(
                    f" - Built-in sorted {BuiltinSortedTimeNs} ns")

                Results.append(
                    f" - Buble sort {BubbleSortTimeNs} ns")

                Results.append(
                    f" - Quick sort {QuickSortTimeNs} ns")

                for line in Results:
                    print(line)

        elif choice == "3":

            if len(Results) == 0:
                print("Measure speeds first.")

            else:
                saveResults(Results)

        elif choice == "0":

            print("Exiting program.")
            print()
            break

        else:

            print("Unknown choice.")

        print()

    Values.clear()
    Results.clear()

    print("Program ending.")

    return None


if __name__ == "__main__":
    main()