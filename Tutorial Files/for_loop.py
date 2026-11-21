# Print numbers from 1 to 5
for number in range(1, 11):
    print(f"Number: {number}")

    # if / else
    if number % 2 == 0:
        print("  Even")
    else:
        print("  Odd")

    # if / elif (else-if) / else
    if number < 4:
        print("  Small number")
    elif number < 8:
        print("  Medium number")
    else:
        print("  Large number")

    # A standalone if
    if number == 5:
        print("  This is five!")



