str_floats = ['1.5', '2.7', '3.14', '4.0', '5.25']
floats = list(map(float, str_floats))
print(floats)  # [1.5, 2.7, 3.14, 4.0, 5.25]

numbers = [10, 20, 30, 40, 50]
plus_five = list(map(lambda x: x + 5, numbers))
print(plus_five)  # [15, 25, 35, 45, 55]
