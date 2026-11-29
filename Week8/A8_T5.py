
import hashlib
import os

FILENAME = "credentials.txt"
DELIMITER = ";"


def showOptions():
    print("Options:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")
    return None


def hashPassword(Password):
    Result = hashlib.md5(Password.encode()).hexdigest()
    return Result


def register():
    Username = input("Insert username: ")
    Password = input("Insert password: ")

    Password = hashPassword(Password)
    ID = 0

    if os.path.exists(FILENAME):
        File = open(FILENAME, "r")

        for Line in File:
            if Line.strip() != "":
                ID += 1

        File.close()

    File = open(FILENAME, "a")
    File.write("{};{};{}\n".format(ID, Username, Password))
    File.close()

    print("User registration completed!")
    return None


def login():
    Username = input("Insert username: ")
    Password = input("Insert password: ")

    Password = hashPassword(Password)

    if os.path.exists(FILENAME):
        File = open(FILENAME, "r")

        for Line in File:
            Row = Line.strip()

            if Row != "":
                Columns = Row.split(DELIMITER)

                if Columns[1] == Username and Columns[2] == Password:
                    File.close()
                    print("Authentication successful!")
                    print()
                    userMenu(Columns[0], Username)
                    return None

        File.close()

    print("Authentication failed!")
    return None


def userMenu(ID, Username):
    while True:
        print("User menu:")
        print("1 - View profile")
        print("2 - Change password")
        print("0 - Logout")

        Choice = input("Your choice: ")

        if Choice == "1":
            print("Profile ID {} - {}".format(ID, Username))

        elif Choice == "2":
            print("Not implemented.")

        elif Choice == "0":
            print("Logging out...")
            break

        else:
            print("Unknown option!")

        print()

    return None


def main():
    print("Program starting.")

    while True:
        showOptions()
        Choice = input("Your choice: ")

        if Choice == "1":
            login()

        elif Choice == "2":
            register()

        elif Choice == "0":
            print("Exiting program.")
            break

        else:
            print("Unknown option!")

        print()

    print()
    print("Program ending.")
    return None


main()
