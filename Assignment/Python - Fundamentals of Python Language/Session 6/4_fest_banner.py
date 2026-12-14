# Write 'fest_banner.py' that asks for a number of rows between 1 and 8 and uses while loops only to print a right-angled star triangle, followed by an inverted star triangle with the same number of rows. Test with 4 rows and paste both triangles as a comment at the end of the file. Hint: `print("*", end="")` stays on the same line; a plain `print()` moves to the next line.
count = int(input("How many rows you want in pattern (within 1-8): "))

# Input validation
if count >=1 and count <=8:
    # Right-Angled triangle
    i=0
    while i <= count:
        j=0
        while j <= i:
            print("*", end="")
            j += 1
        i += 1
        print()

    # Adding an empty line
    print() 

    # Inverted right-angled triangle
    i=count
    while i >= 0:
        j=0
        while j <= i:     
            print("*", end="")
            j += 1
        i -= 1
        print()
else:
    print(f"Not supported rows count: {count}!")

# Output
# *
# **
# ***
# ****
# *****
# ******

# ******
# *****
# ****
# ***
# **
# *