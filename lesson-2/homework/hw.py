name = input("Enter your name: ")
birth_year = int(input("Enter your year of birth: "))
current_year = 2025

age = current_year - birth_year
print(f"Hello {name}, you are {age} years old.")


txt = 'LMaasleitbtui'
txt[0::2]



txt = 'MsaatmiazD'
txt[0::2]

print(car_name)   # Mazda





txt = "I'am John. I am from London"
area = txt.split('from ')[1]
print(area)  




text = input("Enter a string: ")
reversed_text = text[::-1]
print("Reversed string:", reversed_text)





text = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = 0

for char in text:
    if char in vowels:
        count += 1

print("Number of vowels:", count)





numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
max_value = max(numbers)
print("Maximum value:", max_value)



word = input("Enter a word: ")
if word == word[::-1]:
    print(f"{word} is a palindrome.")
else:
    print(f"{word} is not a palindrome.")




email = input("Enter your email: ")
domain = email.split('@')[1]
print("Email domain:", domain)



import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for _ in range(length))

print("Generated password:", password)

