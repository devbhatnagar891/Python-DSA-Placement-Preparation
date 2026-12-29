#find the largest no and second largest no
def largest_and_sec_largest():
    arr = [10, 50, 30, 80, 60]

    largest = 0
    second_largest = 0

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num

        elif num > second_largest and num != largest:
            second_largest = num

    return largest, second_largest
print("largest_and_second_largest:",largest_and_sec_largest())


# Find the smallest
def find_smallest():
    arr = [45, 12, 67, 3, 29]

    smallest = arr[0]

    for num in arr:
        if num < smallest:
            smallest = num

    return smallest
print("Smallest:", find_smallest())


#Count the frequency of elements
arr = [1, 2, 2, 3, 3, 3, 4]

freq = {}
for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
print("frequency of an arr",freq)


# Array traversal
arr = [5, 10, 15, 20, 25]
for i in arr:
    print("array traverse:",i)


#Find the second-smallest distinct element.
arr = [20, 10, 40, 5, 30]
smallest = float('inf')
second_smallest = float('inf')

for num in arr:
    if num < smallest:
        second_smallest = smallest
        smallest = num

    elif num < second_smallest and num != smallest:
        second_smallest = num

print("second smallest no:",second_smallest)   