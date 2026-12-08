# Dictionary                     Methods

# Method	                       Kaam

# keys()	                       Sirf keys deta hai

# values()	                       Sirf values deta hai

# items()	                       Key aur value dono deta hai

# get()	                       Safe tarike se value leta hai

# pop()	                       Ek key delete karta hai

# clear()	                       Sab data delete karta hai

# update()	                   Dictionary update karta hai 



# Interview Questions
# 1. Dictionary kya hoti hai?

# Key-value pair mein data store karne wali mutable collection.

# 2. Dictionary kis symbol se banti hai?

# { } (Curly Braces)

# 3. Key duplicate ho sakti hai?

# ❌ Nahi.

# 4. Value duplicate ho sakti hai?

# ✅ Haan.

# 5. get() aur [] mein difference?
# [] → Key na mile to KeyError.
# get() → Key na mile to None (ya default value) return karta hai.


# student={"name": "Alice", "age": 21, "city": "mumbai"}
# print(student.keys())
# student={"name": "Alice", "age": 21, "city": "mumbai"}
# student["course"] = "Python"
# print(student)

# student={"name": "Alice", "age": 21, "city": "mumbai"}
# (student.pop("city"))
# print(student)

student ={"name":"tznmay","age" : 22}
print(student)