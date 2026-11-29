
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def drawSquare(Dwg):
    print("Insert square")
    x = int(input("- Left edge position: "))
    y = int(input("- Top edge position: "))
    side = int(input("- Side length: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")

    Dwg.add(Rect(insert=(x, y),
                size=(side, side),
                fill=fill,
                stroke=stroke))
    return None


def drawCircle(Dwg):
    print("Insert circle")
    x = int(input("- Center X coord: "))
    y = int(input("- Center Y coord: "))
    radius = int(input("- Radius: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")

    Dwg.add(Circle(center=(x, y),
                   r=radius,
                   fill=fill,
                   stroke=stroke))
    return None
    
    return None


def saveSvg(Dwg):
    filename = input("Insert filename: ")
    answer = input("Proceed (y/n)?: ")

    if answer == "y":
        Dwg.filename = filename
        Dwg.save()

    return None


def main():
    print("Program starting.")
    Dwg = Drawing()

    while True:
        print("Options:")
        print("1 - Draw square")
        print("2 - Draw circle")
        print("3 - Save svg")
        print("0 - Exit")

        choice = input("Your choice: ")

        if choice == "1":
            drawSquare(Dwg)

        elif choice == "2":
            drawCircle(Dwg)

        elif choice == "3":
            saveSvg(Dwg)

        elif choice == "0":
            print("Exiting program.")
            break

        else:
            print("Unknown option!")

    print("Program ending.")
    return None


main()
