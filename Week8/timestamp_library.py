from datetime import datetime

MONTHS = (
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
)

WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
)


def readTimestamps(PFilename, PTimestamps):
    File = open(PFilename, "r")

    for Line in File:
        Row = Line.strip()

        if Row != "":
            Timestamp = datetime.strptime(
                Row, "%Y-%m-%d %H:%M"
            )
            PTimestamps.append(Timestamp)

    File.close()
    return None


def calculateYears(PYear, PTimestamps):
    Count = 0

    for Timestamp in PTimestamps:
        if Timestamp.year == PYear:
            Count += 1

    return Count


def calculateMonths(PMonth, PTimestamps):
    Count = 0

    for Timestamp in PTimestamps:
        if MONTHS[Timestamp.month - 1] == PMonth:
            Count += 1

    return Count


def calculateWeekdays(PWeekday, PTimestamps):
    Count = 0

    for Timestamp in PTimestamps:
        if WEEKDAYS[Timestamp.weekday()] == PWeekday:
            Count += 1

    return Count