#this method is for  the sum og the three digit number .

num = input("Enter the two digit or three digit number :")

sum = 0
for digit in num:
    sum += int(digit)
print("The sum of the digits in the number is :",sum)
