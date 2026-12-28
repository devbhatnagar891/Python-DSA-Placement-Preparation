# Print numbers from 1 to 10
def print_number():
    for _ in range (1, 11) :
        print(_)

print_number()


# Find whether a number is even or odd.
def even_or_odd():
    num = int(input("enter the number:"))
    if num % 2 == 0:
        print("even number")
    else:
        print("odd number")

even_or_odd()


# Calculate the sum of numbers from 1 to 10.
def sum_of_num():
    total = 0
    for i in range(0,11):
        total = total + i
    print("sum =",total)

sum_of_num()


# Find the largest element in [12, 45, 7, 89, 23]
def find_largest():
    arr = [12, 45, 7, 89, 23]
    largest = arr[0]

    for num in arr:
        if num > largest:
            largest = num

    print("Largest number:", largest)

find_largest()


# Count how many even numbers are present in [1, 2, 3, 4, 5, 6, 8].
def even_count():
    arr = [1, 2, 3, 4, 5, 6, 8]
    number = []

    for num in arr:
        if num % 2 == 0:
            number.append(num)

    print("even numbers: ",number)

even_count()


# Reverse a string without using slicing ([::-1]).
def reverse_string():
    text = "python"
    reverse = ""

    for char in text:
        reverse = char + reverse

    print("Reversed string:", reverse)

reverse_string()


# Count vowels in a string.
def count_vowels():
    text = "programming"
    count = 0

    for char in text:
        if char in "aeiou":
            count = count + 1

    print("Total vowels:", count)

count_vowels()


# Find the sum of all elements
def total():
    arr = [10, 20, 30, 40, 50]
    totall = 0

    for num in arr:
        totall = totall + num

    print("Total:", totall)

total()