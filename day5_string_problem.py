# #Print each character
text_1 = "Developer"
for char in text_1:
    print(char)


# #Count characters
text_2 = "programming"
count = 0
for char in text_2:
    count += 1
print("Total characters:", count)


# # Reverse a string
text_3= "Python"
reversed_text = ""
for char in text_3:
    reversed_text = char + reversed_text
print("Reversed string:", reversed_text)


# # Write a Python program to check whether:
text_4 = "madam"
reversed_text = ""
for char in text_4:
    reversed_text = char + reversed_text
if text_4 == reversed_text:
    print(text_4, "is a palindrome")
else:
    print(text_4, "is not a palindrome")


# #Count vowels and consonants
text_5 = "programming"
vowel_count = 0
consonant_count = 0
for char in text_5.lower():
    if char in "aeiou":
        vowel_count += 1
    elif char.isalpha():
        consonant_count += 1
print("Vowels:", vowel_count)
print("Consonants:", consonant_count)


# # Character Frequency
text_6 = "programming"
freq = {}
for char in text_6 :
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

print("Character frequency:", freq)


# Placement-level practice
#First non-repeating character
text = "aabbcdd"

freq = {}

for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

for char in text:
    if freq[char] == 1:
        print("First non-repeating character:", char)
        break

#Check whether two strings are anagrams
str1 = "listen"
str2 = "silent"

if len(str1) != len(str2):
    print("Not anagrams")

freq1 = {}
freq2 = {}
for char in str1:
    if char in freq1:
        freq1[char] += 1
    else:
        freq1[char] = 1

for char in str2:
    if char in freq2:
        freq2[char] += 1
    else:
        freq2[char] = 1

if freq1 == freq2:
    print("The strings are anagrams")
else:
    print("The strings are not anagrams")