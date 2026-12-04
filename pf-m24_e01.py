# Division runs before addition, so a + b / 2 computed 4 + 3 = 7.0.
# Parentheses make the sum happen first.
def average(a, b):
    return (a + b) / 2


print(average(4, 6))
