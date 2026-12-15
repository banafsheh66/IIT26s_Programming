########################################################
# Task A10_T5
# Developer Banafsheh Bakhtiari Ramezani
# Date 2026-12-14
########################################################

def recursiveFactorial(PNum: int) -> int:

    if PNum == 0 or PNum == 1:
        return 1
    else:
        return PNum * recursiveFactorial(PNum - 1)


def main() -> None:

    print("Program starting.")

    number = int(input("Insert factorial: "))

    result = recursiveFactorial(number)

    print(f"Factorial {number}!")

    numbers = []

    for i in range(number, 0, -1):
        numbers.append(str(i))

    if number == 0:
        numbers.append("1")

    print(" * ".join(numbers), "=", result)

    numbers.clear()

    print("Program ending.")

    return None


if __name__ == "__main__":
    main()