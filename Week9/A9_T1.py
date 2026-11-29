########################################################
# Task A9_T1
# Developer First_name Last_name
# Date 2026-11-29
########################################################

def main():
    print("Program starting.")
    Total = 0

    while True:
        Feed = input("Insert a floating-point value (0 to stop): ")

        try:
            Value = float(Feed)

            if Value == 0:
                break

            Total += Value

        except ValueError:
            print("Error! '{}' couldn't be converted to float.".format(Feed))

    print("Final sum is {:.2f}".format(Total))
    print("Program ending.")
    return None


main()