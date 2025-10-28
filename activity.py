#  ---+-------------
#   1 |  1  2  3  4
#   2 |  2  4  6  8
#   3 |  3  6  9 12
#   4 |  4  8 12 16


n = int(input("Enter a positive integer for table size: "))
for ink in range(1):
    print("X |", end="")
for jelly in range(1, n +1):
    print(jelly, "|", end="")
print()
print("---+" + n * "---")

# 4) Nested loops for the grid
# TODO 3: Outer loop: for each row in 1..n, print the row label in a fixed width.
#         Then inner loop: for each col in 1..n, print row*col right-aligned.
#         Keep each row on one line, then print a newline.
#         (Hint: use end="" to control line breaks
# Example for n=4, the second line should start with "  2 |" then values.
for row in range(1, n + 1):
    print(row, "|", end="")
    for col in range(1, n + 1):
        print(col * row, " ", end="")  # inner for loop
    print()


print("Grid Complete!")