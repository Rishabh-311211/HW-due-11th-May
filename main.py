# Get range from user
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

# Create list of squares
squares = [i**2 for i in range(start, end + 1)]

# Separate into odd and even
even_squares = [num for num in squares if num % 2 == 0]
odd_squares = [num for num in squares if num % 2 != 0]

# Display results
print(f"All squares: {squares}")
print(f"Even squares: {even_squares}")
print(f"Odd squares: {odd_squares}")
