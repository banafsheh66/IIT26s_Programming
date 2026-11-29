

import sys


def main():
    print("Program starting.")

    Filename = input("Insert filename: ")

    try:
        File = open(Filename, "r")

        for Line in File:
            print(Line, end="")

        File.close()

    except OSError:
        print('Couldn\'t read file "{}".'.format(Filename))
        sys.exit(1)

    print("Program ending.")
    return None


main()
