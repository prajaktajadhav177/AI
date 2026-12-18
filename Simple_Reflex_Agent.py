rooms = {
    "A": input("Enter status of Room A (Dirty/Clean): "),
    "B": input("Enter status of Room B (Dirty/Clean): "),
}

location = input("Enter starting location (A/B): ").upper()

while True:
    print("\nCurrent location:", location)
    print("Room status:", rooms)

    if rooms[location].lower() == "dirty":
        print("Action: Suck")
        rooms[location] = "Clean"

    elif location == "A":
        print("Action: Move Right")
        location = "B"

    else:
        print("Action: Move Left")
        location = "A"

    if rooms["A"] == "Clean" and rooms["B"] == "Clean":
        print("\nBoth rooms are clean. Goal achieved!")
        break
