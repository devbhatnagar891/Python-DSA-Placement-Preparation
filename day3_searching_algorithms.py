# linear search 
arr = [10, 20, 30, 40, 50]

target = 40

for i in range(len(arr)):
    if arr[i] == target:
        print("Element found at index:", i)
        break
else:
    print("Element not found in the array:",i)


#binary search
arr = [10, 20, 30, 40, 50, 60, 70]

target = 50

low = 0
high = len(arr) - 1

while low <= high:

    mid = (low + high) // 2

    if arr[mid] == target:
        print("Element found at index:", mid)
        break

    elif arr[mid] < target:
        low = mid + 1

    else:
        high = mid - 1

else:
    print("Element not found") 


#Write a function that performs Linear Search
#  and returns the index of the target. 
# If the target does not exist, return -1.
def linear_search(arr, target):

    for i in range(len(arr)):

        if arr[i] == target:
            return i

    return -1


arr = [12, 25, 37, 48, 59]
target = 37

result = linear_search(arr, target)
print(result)


# Find the second occurrence of a target
arr = [10, 20, 30, 20, 40, 20]
target = 20
count = 0

for i in range(len(arr)):
    if arr[i] == target:
        count +=1
        if count == 2:
            print("Second occurrence found at index:", i)
            break

else:
    print("Second occurrence not found in the array")