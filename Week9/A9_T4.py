########################################################
# Task A9_T4
# Developer First_name Last_name
# Date 2026-11-29
########################################################

TEMP_MIN = -273.15
TEMP_MAX = 10000


def collectCelsius():
    Celsius = float(input("Insert Celsius: "))

    if Celsius < TEMP_MIN or Celsius > TEMP_MAX:
        raise Exception("{} temperature out of range.".format(Celsius))

    return Celsius


def main():
    print("Program starting.")

    try:
        Celsius = collectCelsius()
        print("You inserted {} °C".format(Celsius))

    except Exception as Error:
        print(Error)

    print("Program ending.")
    return None


main()