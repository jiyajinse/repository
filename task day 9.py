#Exercise 1
total=0
for i in range(1,11):
    total=total+i
print("Sum:",total)

#Exercise2
numbers = [1,2,3,4,5,6]
for num in numbers:
    if num % 2==0:
        print(num)

#Exercise3
for i in range(1,5):
    for j in range(1,10):
        print(f"{i}*{j}={i*j}", end="\t")
print()