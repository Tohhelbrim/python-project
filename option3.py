def calculate_area(length, width):
    area = length * width
    return area


# Taking input from user
l = float(input("Enter the length: "))
w = float(input("Enter the width: "))

# Calling the function
result = calculate_area(l, w)

# Displaying the result
print("The area of the rectangle is:", result)
