# # # # def largest (numbers):
# # # #     largest=0
# # # #     for num in numbers:
# # # #         if num > largest:
# # # #          largest = num
# # # #     return largest 
# # # # print(largest([20,52,45,18]))
# # # def smallest (numbers):
# # #     smallest=numbers[0]
# # #     for num in numbers:
# # #         if num < smallest:
# # #             smallest=num
# # #     return smallest
# # # print(smallest([18,77,45,28]))
# # # def sum(numbers):
# # #     total=0
# # #     for num in numbers:
# # #         total =total + num
# # #     return total
# # # print(sum([45,10,18,28,]))
# # # def odd(numbers):
# # #     count=0
# # #     for num in numbers:
# # #         if num % 2 != 0:
# # #            count= count+1
# # #     return count
# # # print(odd([4,5,7,28,20]))
# # # def reverse(text):
# # #     reverse = " "
# # #     for ch in text:
# # #         reverse = ch + reverse
# # #     return reverse
# # # print(reverse("tanmay"))
# # # def add(a,b):
# # #     return a+b
# # # print(add(10,20))
# # # def square(num):
# # #      return num*num
# # # print(square(5))
# # # def odd_even(num):
# # #         if num % 2 == 0:
# # #             return "even"
# # #         else:
# # #             return "odd"
# # # print(odd_even(5))
# # # print(odd_even(10))

# # def positive_negative(num):
# #     if num > 0:
# #         return "positive"
# #     elif num < 0:
# #         return"negative"
# # print(positive_negative(-5))
# # print(positive_negative(10))
# # print(positive_negative(1))
# # def odd(num):
# #     if num % 2!= 0:
# #      return "odd"
# # print(odd(5))
# # def even_odd(num):
# #    if num % 2 == 0:
# #       return "even"
# #    else :
# #       return "odd"
# # print(even_odd(5))
# # print(even_odd(10))

# # def reverse(text):
# #     reverse = " "
# #     for ch in text:
# #        reverse = ch + reverse
# #     return reverse
# # print(reverse("tanmay"))



# # def reverse(text):
# #    reverse = " "
# #    for ch in text:
# #       reverse = ch + reverse
# #    return reverse
# # print(reverse("python"))

# a = int(input("enter the first number:"))   
# b = int(input("enter the second number:"))   
# def add (a, b):
#     return(a+b)
# print(add(a, b))   
      
# a = int(input("enter the number:"))  
# def square():
   #  return (a*a)
# print(square())

# a = int(input("enter the number:"))  
# b = int(input("enter the number:"))  
# c = int(input("enter the number:"))  
# def largest():
#     if a > b and a > c:
#         return "a"
#     elif b > a and b > c :
#         return "b"
#     else :
#         return "c"
# print(largest())    

# def sum ():
#     total = 0
#     for i in range(1,11):
#      total = total + i
#     return total
# print(sum())



def even():
    count = 0 
    for i in range (1,11):
        if i % 2 == 0 :
         count= count + 1
    return count
print(even())

    
def odd():
    count = 0 
    for i in range (1,11):
        if i % 2 != 0 :
         count= count + 1
    return count
print(odd())

number = int(input("enter the number:"))
def factorial():
 fact = 1
 for i in range(1 ,number + 1):
    fact = fact * i
 return fact
print(factorial())