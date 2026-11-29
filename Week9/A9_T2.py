
import sys


def main():
    print("Program starting.")

    Code = int(input("Insert exit code(0-255): "))

    if Code == 0:
        print("Clean exit")
    else:
        print("Error code")

    sys.exit(Code)


main()
