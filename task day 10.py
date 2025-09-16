# Exersice 1

password = ""

while password != "python123":
    password = input("Enter password: ")
else:
    print("Correct password!")



#Exersice 2

numbers = [1, 2, 3, 4, 5]
target = 6

for num in numbers:
    if num == target:
        print("Number found!")
        break
else:
    print("Number not found!")



#EXERSICE 3

secret = 7

for i in range(3):   
    guess = int(input("Guess the number: "))
    if guess == secret:
        print("Correct! You guessed it!")