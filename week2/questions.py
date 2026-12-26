# Question 1: Shop Discount

items = int(input("Enter the number of items you want to buy: "))

if items > 3:
    print("Discount applied")
else:
    print("No discount")

# Question 2: Get Expensive Products

def get_expensive_products(prices):
    expensive_products = []

    for price in prices:
        if price > 100:
            expensive_products.append(price)

    return expensive_products


prices = [120, 45, 300, 85, 150]

result = get_expensive_products(prices)

print("Expensive products:", result)

# Question 3: User Activity Logger

file = open("week2/log.txt", "a")

file.write("User logged in\n")

file.close()

file = open("week2/log.txt", "r")

history = file.read()

print("Full Log History:")
print(history)

file.close()


# Question 4: Get Student Grade

def get_grade(student_grades, student_name):

    try:
        return student_grades[student_name]

    except KeyError:
        return "Student not found in the system"


student_grades = {
    "John": "A",
    "Sara": "B",
    "Musa": "A"
}

student_name = input("Enter student name: ")

result = get_grade(student_grades, student_name)

print(result)


# Question 5: Read Sales Data

sales = []

file = open("week2/sales.txt", "r")

for line in file:
    try:
        number = int(line)
        sales.append(number)

    except ValueError:
        continue

file.close()

print("Valid sales:", sales)


# Question 6: Calculate Total Sales

total = 0

file = open("week2/sales.txt", "r")

for line in file:
    try:
        number = int(line)
        total = total + number

    except ValueError:
        continue

file.close()

print("Total sales:", total)


# Question 7: FizzBuzz

def fizz_buzz(n):

    result = []

    for number in range(1, n + 1):

        if number % 3 == 0 and number % 5 == 0:
            result.append("FizzBuzz")

        elif number % 3 == 0:
            result.append("Fizz")

        elif number % 5 == 0:
            result.append("Buzz")

        else:
            result.append(str(number))

    return result


n = int(input("Enter a number: "))

print(fizz_buzz(n))


# Question 8: Move Zeroes

def move_zeroes(nums):

    position = 0

    for number in nums:

        if number != 0:
            nums[position] = number
            position = position + 1

    while position < len(nums):
        nums[position] = 0
        position = position + 1


nums = [0, 1, 0, 3, 12]

move_zeroes(nums)

print("After moving zeroes:", nums)


# Question 9: Two Sum

def two_sum(nums, target):

    for i in range(len(nums)):

        for j in range(i + 1, len(nums)):

            if nums[i] + nums[j] == target:
                return [i, j]


nums = [2, 7, 11, 15]
target = 9

result = two_sum(nums, target)

print("Indexes:", result)


# Question 10: Palindrome Number

def is_palindrome(x):

    if x < 0:
        return False

    original = x
    reversed_number = 0

    while x > 0:

        digit = x % 10

        reversed_number = reversed_number * 10 + digit

        x = x // 10

    return original == reversed_number


number = int(input("Enter a number: "))

print(is_palindrome(number))

# Question 11: Square Root

def my_sqrt(x):
    if x < 0:
        return "Please enter a non-negative number"

    result = 0

    while (result + 1) * (result + 1) <= x:
        result = result + 1

    return result


number = int(input("Enter a non-negative number: "))
print("Square root:", my_sqrt(number))

# Question 12: Read Numbers and Calculate Sum

total = 0

file = open("week2/numbers.txt", "r")

for line in file:
    try:
        number = int(line)
        total = total + number

    except ValueError:
        continue

file.close()

print("Sum =", total)

# Question 13: Convert File Text to Uppercase

try:
    file = open("week2/message.txt", "r")

    text = file.read()

    uppercase_text = text.upper()

    print(uppercase_text)

    file.close()

except FileNotFoundError:
    print("File not found!")

# Question 14: Find Student Score

students = {
    "John": 85,
    "Sara": 92,
    "Fraol": 78
}

student_name = input("Enter student name: ")

try:
    print("Student score:", students[student_name])

except KeyError:
    print("Student not found!")

# Question 15: Word Frequency Counter

sentence = input("Enter a sentence: ")

words = sentence.split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] = word_count[word] + 1
    else:
        word_count[word] = 1

print(word_count)

# Question 16: Invert a Dictionary

students = {
    "John": "A",
    "Sara": "B",
    "Musa": "A"
}

inverted = {}

for name, grade in students.items():
    if grade in inverted:
        inverted[grade].append(name)
    else:
        inverted[grade] = [name]

print(inverted)