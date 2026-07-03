# sum of squares
numbers = [1, 2, 3, 4, 5]
sum_of_squares = 0

for num in numbers:
    sum_of_squares += num ** 2

print("Sum of squares:", sum_of_squares)

#function to print character
def print_characters(text):
    for char in text:
        print(char)

# Example usage
print_characters("Python")

# max num in list
numbers = [10, 25, 7, 89, 34]

max_number = numbers[0]

for num in numbers:
    if num > max_number:
        max_number = num

print("Maximum number:", max_number)

# fibonacci 
a, b = 0, 1

print("First 10 Fibonacci numbers:")

for _ in range(10):
    print(a)
    a, b = b, a + b
