########################################################
# Task A9_T6
# Developer First_name Last_name
# Date 2026-11-29
########################################################

def saveLines(Lines):
    Filename = input("Insert filename: ")

    File = open(Filename, "w")

    for Line in Lines:
        File.write(Line + "\n")

    File.close()
    return None


def showMenu():
    print("Options:")
    print("1 - Insert line")
    print("2 - Save lines")
    print("0 - Exit")
    return None


def main():
    print("Program starting.")
    Lines = []

    try:
        while True:
            showMenu()
            Choice = input("Your choice: ")

            if Choice == "1":
                Text = input("Insert text: ")
                Lines.append(Text)

            elif Choice == "2":
                saveLines(Lines)
                Lines.clear()

            elif Choice == "0":
                break

            else:
                print("Unknown option!")
                print()

    except KeyboardInterrupt:

        if len(Lines) == 0:
            print("Closing suddenly.")

        else:
            print("Keyboard interrupt and unsaved progress!")
            Answer = input("Save before quit(y/n)?: ")

            if Answer == "y":
                saveLines(Lines)

    print("Program ending.")
    return None


main()