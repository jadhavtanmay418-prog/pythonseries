# Set kya hota hai?

# Set me duplicate values allowed nahi hoti.
# Set unordered hota hai (items ka order fixed nahi hota).

# Example:

# numbers = {10, 20, 30, 20, 40}
# print(numbers)

# Output:

# {10, 20, 30, 40}

# 20 sirf ek baar aaya.



# 1. add()
# Set me ek nayi value add karta hai.
# numbers = {10, 20, 30}
# numbers.add(40)
# print(numbers)

# Output:

# {10, 20, 30, 40}


# 2. remove()
# Di hui value ko remove karta hai.
# numbers = {10, 20, 30}
# numbers.remove(20)
# print(numbers)

# Output:
# {10, 30}

# ⚠️ Agar value set me nahi hogi to KeyError aayega.

# 3. discard()

# Ye bhi value remove karta hai.

# numbers = {10, 20, 30}

# numbers.discard(20)
# print(numbers)

# Output:

# {10, 30}

# Difference:

# remove() → Error de sakta hai.
# discard() → Error nahi deta.
# 4. pop()

# Set se koi bhi ek element remove karta hai.

# numbers = {10, 20, 30}

# print(numbers.pop())
# print(numbers)

# ⚠️ Set unordered hota hai, isliye kaunsa element remove hoga, us par bharosa mat karo.

# 5. clear()

# Pura set khaali kar deta hai.

# numbers = {10, 20, 30}

# numbers.clear()
# print(numbers)

# Output:

# set()
# 6. copy()

# Set ki copy banata hai.

# a = {1, 2, 3}

# b = a.copy()

# print(b)

# Output:

# {1, 2, 3}
# 7. union()

# Dono sets ko mila deta hai.

# a = {1, 2, 3}
# b = {3, 4, 5}

# print(a.union(b))

# Output:

# {1, 2, 3, 4, 5}
# 8. intersection()

# Dono sets me common values deta hai.

# a = {1, 2, 3}
# b = {2, 3, 4}

# print(a.intersection(b))

# Output:

# {2, 3}
# 9. difference()

# Pehle set me jo values hain aur doosre me nahi hain.

# a = {1, 2, 3}
# b = {2, 3, 4}

# print(a.difference(b))

# Output:

# {1}
# 10. symmetric_difference()

# Jo values common nahi hain, sirf wahi deta hai.

# a = {1, 2, 3}
# b = {2, 3, 4}

# print(a.symmetric_difference(b))

# Output:

# {1, 4}
# Interview me sabse important methods

# Method	Use 

# add()	Value add karna

# remove()	Value remove karna (error aa sakta hai)

# discard()	Value remove karna (error nahi aata)

# pop()	Koi bhi ek value remove karna

# clear()	Set empty karna

# copy()	Copy banana

# union()	Dono sets ko jodna

# intersection()	Common values

# difference()	Sirf pehle set ki alag values

# # symmetric_difference()	Dono sets ki alag-alag values

# examples:

# a = {1, 2, 3}
# b = {2, 3, 4}
# print(a.union(b))


# a = {1, 2, 3, 4, 5}
# (a.remove(3))
# print(a)

# a = {1, 2, 3, 4, 5}
# print(a.pop())
# print(a)


# a = {1, 2, 3, 4, 5}
# print(a.clear())
# print(a)

# a = {1, 2, 3, 4, 5}
# print(a.copy())
# print(a)

# a = {1, 2, 3, 4, 5}
# b={4,5,6,7,8}
# print(a.union(b))

a = {1, 2, 3, 4, 5}
b= {4,5,6,7,8}
print(a.intersection(b))


