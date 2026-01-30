

def get_numbers_generators():
    for i in range(5):
        yield i

result = get_numbers_generators()
# print(result, end="\n")

# print(next(result))
# print(next(result))
# print(next(result))
# print(next(result))
# print(next(result))


# Actually kya hota hai (clear mental model):
# for loop next() call karta hai
# Control generator ke while loop me jata hai
# yield milta hai → value bahar jati hai
# Generator pause hota hai
# Control wapas for loop ko milta hai
# Next iteration → next() again

# internally for loop next call kar rha h jab tak StopIteration error na aaye


# def countdown(n):
#     while n > 0:
#         yield n
#         n-=1

# for num in countdown(5):
#     print(num)



# -----------

# Even number Generator

# def even_numbers(limit):
#     n = 0
#     while n<=limit:
#         yield n
#         n+=2

# for num in even_numbers(10):
#     print(num)


def fibonacci(limit):
    a, b = 0,1
    count = 0
    while count<=limit:
        yield a
        a, b = b, a+b
        count+=2

# for num in fibonacci(10):
#     print(num)

# ----------

# infinite sequences

def infinite_number():
    n = 0
    while True:
        yield n
        n += 1

gen = infinite_number()

# for _ in range(5):
#     print(next(gen))



def read_large_file(file_path):
    with open(file_path) as file:
        for line in file:
            yield line.strip()

# for line in read_large_file("python/intermediateConcepts/test.txt"):
#     print(line)


# ------------
# Data pipeline

def read_data():
    for i in range(1, 6):
        yield i

def square_data(numbers):
    for n in numbers:
        yield n ** 2

def filter_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            yield n

# Pipeline banaya
data = read_data()
squared = square_data(data)
even_squared = filter_even(squared)

# for num in even_squared:
#     print(num)

# Output: 4, 16
# (1² = 1, 2² = 4✓, 3² = 9, 4² = 16✓, 5² = 25)


# 👉 Har generator apne input generator ko drive karta hai.

# Execution ko chain me samjho (step-by-step)
# Last line:
# for num in even_squared:
#     print(num)


# Ye internally karta hai:

# next(even_squared)

# filter_even ka for loop kya kar raha hai?
# for n in numbers:   # numbers = squared


# Ye internally:

# n = next(squared)


# Matlab filter_even khud next() call kar raha hai on squared

# Ab square_data ka for loop
# for n in numbers:   # numbers = data


# Ye internally:

# n = next(data)

# Ab read_data
# yield i


# Value upar bhejta hai

# Pure pipeline ka control flow (VERY IMPORTANT)
# for num in even_squared
#         ↓
# next(even_squared)
#         ↓
# filter_even → next(squared)
#         ↓
# square_data → next(data)
#         ↓
# read_data → yield i


# ⬆️ phir values reverse order me upar aati hain

# Why for loop is REQUIRED in each generator

# Generator pull-based hota hai

# Jo upar hai, wo niche se data maangta hai

# Har stage ko next stage se repeatedly data lena hota hai

# Isliye:

# square_data ko baar-baar next(data) chahiye

# filter_even ko baar-baar next(squared) chahiye

# Ye kaam for loop karta hai.

# Agar for loop hata do to kya hoga? (example)
# def square_data(numbers):
#     yield numbers ** 2   # ❌ wrong


# numbers ek generator hai, number nahi

# Sirf ek value milegi, pipeline toot jayegi

# Interview-ready one-liner

# “Each generator in the pipeline drives the previous generator using a for-loop, pulling one value at a time and yielding transformed results.”

# Final mental model (yaad rakhna)

# for loop = repeated next()

# Har generator consumer bhi hai aur producer bhi

# Pipeline lazy, memory-efficient, one-value-at-a-time chalta hai

# Tum generators ka most important concept samajh chuke ho.


# --------------

numbers_generator = (x**2 for x in range(10))

# print(numbers_generator)
# print(next(numbers_generator))
# print(next(numbers_generator))
# print(next(numbers_generator))


# ----------

def gen1():
    yield 1
    yield 2

def gen2():
    yield 3
    yield 4
    yield 5

def combined():
    yield from gen1()
    yield from gen2()

for num in combined():
    print(num)



