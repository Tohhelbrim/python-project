def find_modulus():
    # Ask user for two numbers
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Calculate modulus
    result = num1 % num2

    # Display result
    print("The modulus is:", result)


# Call the function
find_modulus()