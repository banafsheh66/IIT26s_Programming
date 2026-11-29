########################################################
# Task A9_T2
# Developer First_name Last_name
# Date 2026-11-29
########################################################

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