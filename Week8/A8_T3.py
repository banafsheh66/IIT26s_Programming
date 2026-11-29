
def showOptions():
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")
    return None


def readValues(PFilename, PValues):
    PValues.clear()

    File = open(PFilename, "r")

    for Line in File:
        Row = Line.strip()

        if Row != "":
            Value = float(Row)
            PValues.append(Value)

    File.close()
    return None


def calculateSum(PValues):
    Result = sum(PValues)
    return round(Result, 1)


def calculateAverage(PValues):
    if len(PValues) == 0:
        return 0.0

    Result = sum(PValues) / len(PValues)
    return round(Result, 1)


def main():
    print("Program starting.")

    Values = []

    while True:
        showOptions()
        Choice = input("Your choice: ")

        if Choice == "1":
            Filename = input("Insert filename: ")
            readValues(Filename, Values)
            continue

        elif Choice == "2":
            print("Amount of values", len(Values))

        elif Choice == "3":
            Result = calculateSum(Values)
            print("Sum of values", Result)

        elif Choice == "4":
            Result = calculateAverage(Values)
            print("Average of values", Result)

        elif Choice == "0":
            print("Exiting program.")
            break

        else:
            print("Unknown option!")

        print()

    print()
    print("Program ending.")
    return None


main()
