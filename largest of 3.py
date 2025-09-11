# a=int(input("enter first no:"))
# b=int(input("enter 2nd no:"))
# c=int(input("enter 3rd no:"))

# largest=a
# if b > largest:
#     largest=b
# if c > largest:
#     largest=c

# print("largest no is:",largest)
    

#else-if

# a = int(input("Enter 1st no: "))
# b = int(input("Enter 2nd no: "))
# c = int(input("Enter 3rd no: "))

# if a > b:
#     if a > c:
#         largest = a
#     else:
#         largest = c
# else:
#     if b > c:
#         largest = b
#     else:
#         largest = c

# print("The largest no is:", largest)


#if-elif-else
a = int(input("Enter 1st no: "))
b = int(input("Enter 2nd no: "))
c = int(input("Enter 3rd no: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("The largest no is:", largest)