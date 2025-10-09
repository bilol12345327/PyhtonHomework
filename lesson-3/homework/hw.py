





list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)





fruits = ["apple", "banana", "mango", "orange", "grape"]
print(fruits[2])  # third fruit (index starts at 0)


numbers = [10, 20, 30, 40, 50]
first = numbers[0]
middle = numbers[len(numbers)//2]
last = numbers[-1]
new_list = [first, middle, last]
print(new_list)




movies = ["Inception", "Avatar", "Interstellar", "Titanic", "The Dark Knight"]
movies_tuple = tuple(movies)
print(movies_tuple)



cities = ["London", "New York", "Paris", "Tokyo"]
print("Paris" in cities)





nums = [1, 2, 3]
duplicated = nums * 2
print(duplicated)




numbers = [10, 20, 30, 40, 50]
numbers[0], numbers[-1] = numbers[-1], numbers[0]
print(numbers)



nums = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(nums[3:8])  # index 3 to 7


colors = ["blue", "red", "blue", "green", "blue"]
print(colors.count("blue"))




animals = ("cat", "dog", "lion", "tiger")
print(animals.index("lion"))



tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
merged = tuple1 + tuple2
print(merged)




my_list = [1, 2, 3, 4]
my_tuple = (10, 20, 30)
print(len(my_list))
print(len(my_tuple))




numbers = (5, 10, 15, 20, 25)
numbers_list = list(numbers)
print(numbers_list)


nums = (12, 45, 3, 78, 23)
print(max(nums))
print(min(nums))




words = ("hello", "world", "python", "rocks")
print(words[::-1])

