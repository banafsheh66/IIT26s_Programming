########################################################
# Task A10_T7
# Developer Banafsheh Bakhtiari Ramezani
# Date 2026-12-14
########################################################

import random

random.seed(1234)


def layMines(PMineField: list[list[int]], PMines: int):

    rows = len(PMineField)

    if rows == 0:
        return None

    cols = len(PMineField[0])

    if PMines < 0 or PMines > rows * cols:
        return None

    count = 0

    while count < PMines:

        row = random.randint(0, rows - 1)
        col = random.randint(0, cols - 1)

        if PMineField[row][col] != 9:

            PMineField[row][col] = 9
            count = count + 1

    return None


def calculateNearbys(PMineField: list[list[int]]) -> None:

    rows = len(PMineField)

    if rows == 0:
        return None

    cols = len(PMineField[0])

    for row in range(rows):

        for col in range(cols):

            if PMineField[row][col] != 9:

                count = 0

                for i in range(row - 1, row + 2):

                    for j in range(col - 1, col + 2):

                        if 0 <= i < rows and 0 <= j < cols:

                            if PMineField[i][j] == 9:
                                count = count + 1

                PMineField[row][col] = count

    return None


def generateMinefield(
        PMineField: list[list[int]],
        PRows: int,
        PCols: int,
        PMines: int) -> None:

    PMineField.clear()

    if PRows <= 0 or PCols <= 0:
        return None

    if PMines < 0 or PMines > PRows * PCols:
        return None

    for i in range(PRows):

        PMineField.append([])

        for j in range(PCols):

            PMineField[i].append(0)

    layMines(PMineField, PMines)

    calculateNearbys(PMineField)

    return None


def showBoard(PMineField: list[list[int]]) -> None:

    for row in PMineField:

        print(row)

    return None


def saveBoard(PMineField: list[list[int]]) -> None:

    filename = input("Insert filename: ")

    file = open(filename, "w", encoding="UTF-8")

    for row in PMineField:

        values = []

        for number in row:

            values.append(str(number))

        file.write(",".join(values) + "\n")

    file.close()

    return None


def menu() -> None:

    print("Options:")
    print("1 - Generate minesweeper board")
    print("2 - Show generated board")
    print("3 - Save generated board")
    print("0 - Exit")

    return None


def main() -> None:

    MineField: list[list[int]] = []

    print("Program starting.")

    while True:

        menu()

        choice = input("Your choice: ")

        if choice == "1":

            rows = int(input("Insert rows: "))
            cols = int(input("Insert columns: "))
            mines = int(input("Insert mines: "))

            if rows <= 0 or cols <= 0:
                print("Invalid board size.")

            elif mines < 0 or mines > rows * cols:
                print("Invalid number of mines.")

            else:
                generateMinefield(MineField, rows, cols, mines)

        elif choice == "2":

            if len(MineField) == 0:
                print("Generate board first.")

            else:
                showBoard(MineField)

        elif choice == "3":

            if len(MineField) == 0:
                print("Generate board first.")

            else:
                saveBoard(MineField)

        elif choice == "0":

            print("Exiting program.")
            print()
            break

        else:

            print("Unknown choice.")

        print()

    MineField.clear()

    print("Program ending.")

    return None


if __name__ == "__main__":
    main()