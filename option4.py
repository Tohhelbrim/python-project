def get_factors():
    num = 4
    factors = []

    for i in range(1, num + 1):
        if num % i == 0:
            factors.append(i)

    return factors


# Calling the function
result = get_factors()

# Displaying the result
print("Factors of 4 are:", result)