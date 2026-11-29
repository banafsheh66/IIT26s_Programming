########################################################
# Task A9_T5
# Developer First_name Last_name
# Date 2026-11-29
########################################################

def collectValue(Color):
    Feed = input("Insert {}: ".format(Color))

    try:
        Value = int(Feed)

    except ValueError:
        raise Exception('"{}" is non-numeric value.'.format(Feed))

    if Value < 0 or Value > 255:
        raise Exception('Value "{}" is out of the range 0-255.'.format(Value))

    return Value


def main():
    print("Program starting.")

    try:
        Red = collectValue("red")
        Green = collectValue("green")
        Blue = collectValue("blue")

        Hex = "#{:02x}{:02x}{:02x}".format(Red, Green, Blue)

        print("RGB Details:")
        print("- Red {}".format(Red))
        print("- Green {}".format(Green))
        print("- Blue {}".format(Blue))
        print("- Hex {}".format(Hex))

    except Exception as Error:
        print(Error)
        print("Couldn't perform the designed task due to the invalid input values.")

    print("Program ending.")
    return None


main()