# Basic Star Pattern
print("Star Pattern\n")

for i in range(1, 6):  # Loop for rows (1 to 5)
    for j in range(i):  # Loop for printing stars in each row
        print("*", end="")
    print()  # Move to next line after each row

# Inverted Star Pattern
print("\nInverted Star Pattern\n")

for i in range(5, 0, -1):  # Loop for rows (5 down to 1)
    for j in range(i):  # Loop for printing stars in each row
        print("*", end="")
    print()  # Move to next line after each row
