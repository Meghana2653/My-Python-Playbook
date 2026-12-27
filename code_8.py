# Basic Unpacking
a, b, c = [1, 2, 3]
print(f"a: {a}, b: {b}, c: {c}\n")
# Extended Iterable Unpacking with *
a, b, * c = [1, 2, 3, 4, 5]
print(f"a: {a}, b: {b}, c: {c}\n")
# Ignoring Values
a, _, c = [1, 2, 3]
# Unpacking Nested Structures
data = ("Alice", (25, "Engineer"))
name, (age, profession) = data      