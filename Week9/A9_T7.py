########################################################
# Task A9_T7
# Developer First_name Last_name
# Date 2026-11-29
########################################################

import sys
import os


def showHelp():
    print("Invalid amount of arguments.")
    print("[USAGE] python A9_T7.py src_file dst_file")
    return None


def copyFile(PSrcFile, PDstFile):
    print('Copying file "{}" to "{}".'.format(PSrcFile, PDstFile))

    Proceed = True

    if os.path.exists(PDstFile):
        print('Destination file "{}" already exists.'.format(PDstFile))
        Answer = input("Do you want to overwrite it? (y/n): ")

        if Answer != "y":
            Proceed = False

    if Proceed:
        try:
            File = open(PSrcFile, "r")
            Content = File.read()
            File.close()

            File = open(PDstFile, "w")
            File.write(Content)
            File.close()

        except OSError:
            print('Couldn\'t copy "{}" to "{}".'.format(PSrcFile, PDstFile))
            print("Exiting program.")
            sys.exit(-1)

    return None


def main():
    print("Program starting.")

    if len(sys.argv) == 3:
        SrcFile = sys.argv[1]
        DstFile = sys.argv[2]

        print('Source file "{}"'.format(SrcFile))
        print('Destination file "{}"'.format(DstFile))

        copyFile(SrcFile, DstFile)

    else:
        showHelp()

    print("Program ending.")
    return None


main()