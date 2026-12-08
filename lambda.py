
# Lambda ek anonymous (naam ke bina) function hota hai. Iska use chhote aur simple functions ko
# ek hi line me likhne ke liye kiya jata hai.# Lambda Function ko anonymous function bhi kehte hain.

# Lambda function me return kyu nahi likhte?

# Answer:
# Kyunki lambda function ka expression automatically return ho jata hai.
# Isliye return keyword ki zarurat nahi hoti.

# Function aur Lambda me Difference

# Normal Function

# def square(x):
#     return x * x
# print(square(5))

# Output:
# 25


# Lambda Function

# square = lambda x: x * x

# print(square(5))

# Output:

# 25

# Dono ka output same hai.

# Lambda ka Syntax
# lambda parameters: expression

# Yahan:

# lambda → Keyword
# parameters → Input
# expression → Jo value return hogi

# Lambda me return nahi likhte. Expression ka result automatically return ho jata hai.

# Example 1: Do numbers ka sum

# Normal Function:

# def add(a, b):
#     return a + b

# print(add(10, 20))

# Lambda:

# add = lambda a, b: a + b

# print(add(10, 20))

# Output:

# 30
# Example 2: Even ya Odd
# check = lambda x: x % 2 == 0

# print(check(8))
# print(check(5))

# Output:

# True
# False
# Example 3: Teen numbers ka average
# average = lambda a, b, c: (a + b + c) / 3

# print(average(10, 20, 30))

# Output:

# 20.0

# example:

even = lambda x: x % 2 == 0
print(even(7))

average =lambda a,b,c :(a+b+c)/3
print(average(20,45,85))

cube=lambda x: x * x *x
print(cube(7))

largest= lambda a,b: a if a>b else b
print(largest(10, 20))


check = lambda x: x % 2!= 0
print(check(7))