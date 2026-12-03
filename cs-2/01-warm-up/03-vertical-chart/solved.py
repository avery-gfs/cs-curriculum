# Given a list of integers each greater than zero, generate a vertical bar
# chart where each number `n` is shown as a bottom-aligned column of `X`
# characters of height `n`.
#
# For the numbers [1, 4, 2, 7, 3, 1] the output should be:
#
#    X
#    X
#    X
#  X X
#  X XX
#  XXXX
# XXXXXX


numbers = [1, 4, 2, 7, 3, 1]

for threshold in range(max(numbers), 0, -1):
    for n in numbers:
        print("X" if n >= threshold else " ", end="")
    print()


# Alternative

# for threshold in range(max(numbers), 0, -1):
#     row = ""
#
#     for n in numbers:
#         row += "X" if n >= threshold else " "
#
#     print(row)
