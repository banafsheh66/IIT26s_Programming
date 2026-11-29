import timestamp_library


def showOptions():
    print("Options:")
    print("1 - Calculate amount of timestamps during year")
    print("2 - Calculate amount of timestamps during month")
    print("3 - Calculate amount of timestamps during weekday")
    print("0 - Exit")
    return None


def main():
    print("Program starting.")

    Timestamps = []
    Filename = input("Insert filename: ")

    timestamp_library.readTimestamps(Filename, Timestamps)

    while True:
        showOptions()
        Choice = input("Your choice: ")

        if Choice == "1":
            Year = int(input("Insert year: "))
            Count = timestamp_library.calculateYears(
                Year, Timestamps
            )
            print("Amount of timestamps during year '{}' is {}".format(Year, Count))

        elif Choice == "2":
            Month = input("Insert month: ")
            Count = timestamp_library.calculateMonths(
                Month, Timestamps
            )
            print("Amount of timestamps during month '{}' is {}".format(Month, Count))

        elif Choice == "3":
            Weekday = input("Insert weekday: ")
            Count = timestamp_library.calculateWeekdays(
                Weekday, Timestamps
            )
            print("Amount of timestamps during weekday '{}' is {}".format(Weekday, Count))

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