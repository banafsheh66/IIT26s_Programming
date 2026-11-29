import time


def menue_driven():
    print("Options:")
    print("1 - Set pause duration")
    print("2 - Activate pause")
    print("0 - Exit")
    return None


def main():
    print("Program starting.")
    duration = None

    while True:
        menue_driven()
        choice = input("Your choice: ")

        if choice == "1":
            duration = float(input("Insert pause duration (s): "))
            continue

        elif choice == "2":
            if duration is None:
                print("Pause is not set. Set pause first.")
            else:
                print("Pausing for {} seconds.".format(duration))
                time.sleep(duration)
                print("Unpaused.")

        elif choice == "0":
            print("Exiting program.")
            break

        else:
            print("Unknown option!")

        print()

    print()
    print("Program ending.")
    return None


main()