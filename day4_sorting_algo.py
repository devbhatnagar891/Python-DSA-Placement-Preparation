#bubble sort question in ascending order.
arr = [40, 10, 30, 20, 50]
n = len(arr)

for i in range(n):
    for j in range(0,n - i -1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]

print("Sorted array is:", arr)

arr = [40, 10, 30, 20, 50]


#bubble sort question descending order
arr = [15, 5, 25, 10, 20]
n =len(arr)

for i in range(n):  
    for j in range(0,n - i -1):
            if arr[j] < arr[j + 1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    
print("Sorted array is:", arr)


#selection sort in ascending order
arr = [35, 10, 25, 5, 15]
n = len(arr)

for i in range(n):

    min_index = i

    for j in range(i + 1, n):

        if arr[j] < arr[min_index]:
            min_index = j

    arr[i], arr[min_index] = arr[min_index], arr[i]

print("Sorted array:", arr)



#selection sort in descending order
arr = [45, 15, 35, 5, 25]
n = len(arr)

for i in range(n):
    max_index = i

    for j in range(i + 1, n):

        if arr[j] > arr[max_index]:
            max_index = j

    arr[i], arr[max_index] = arr[max_index], arr[i]

print("Sorted array:", arr)


# insertion sort in ascending order
arr = [30, 10, 40, 20, 50]

n = len(arr)

for i in range(1, n):

    key = arr[i]
    j = i - 1

    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1

    arr[j + 1] = key

print("Sorted array:", arr)

