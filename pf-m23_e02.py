# The exception was raised by int("abc") inside read_value():
# "abc" is not valid text of an integer, so int() raised ValueError.
def read_value():
    return int("42")


print(read_value())
