#Reverse an array using two pointers technique
arr = [5, 15, 25, 35, 45, 55]
left = 0
right = len(arr) - 1

while left < right:
    arr[left], arr[right] = arr[right], arr[left]

    left = left +1
    right = right -1

print("Reversed array is:", arr)


#Palindrome using Two Pointers
text = "madam"
left = 0
right = len(text) - 1

while left < right:
    if text[left] != text[right]:
        print(text, "is not a palindrome")
        break

    left += 1
    right -= 1

else:
    print(text, "is a palindrome")


#Palindrome using Two Pointers
text_1 = "abca"
left = 0
right = len(text_1) - 1

while left < right:
    if text_1[left] != text_1[right]:
        print(text, "is not a palindrome")
        break

    left += 1
    right -= 1

else:
    print(text_1, "is a palindrome")

#Two Sum using Two Pointers with sorted array
arr_1 = [10, 20, 30, 40, 50]
target = 50
left = 0
right = len(arr_1) - 1
while left < right:
    current_sum = arr_1[left] + arr_1[right]
    if current_sum == target:
        print("Pair found:", arr_1[left], "and", arr_1[right])
        break
    elif current_sum < target:
        left += 1
    else:
        right -= 1
else:
    print("No pair found that adds up to", target)