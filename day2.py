## fail or pass

# marks = int(input("Enter your marks :"))
# if marks == 35:
#     print("Result : PASS")
# elif marks >= 70:
#     print("Result : you got S grade")
# else:
#     print("Result : FAIL")

## find num even or odd

# num = int(input("Enter a number to identify even or odd :"))
# if num%2 == 0:
#     print("The number is even")
# else:
#     print("The number is odd")

## max num 

# A = int(input("Enter num1 :"))
# B = int(input("Enter num2 :"))
# print(max(A, B))

## min num

# A = int(input("Enter num1 :"))
# B = int(input("Enter num2 :"))
# print(min(A, B))

## length of a character

# a = "siva"
# print(len(a))

## password stronger or weeker

# password = input("Enter a password :")
# if len(password) >= 8:
#     print("The password is stronger")
# else :
#     print("The password is weeker")

## finding grade

# marks = int(input("Enter the marks :"))
# if marks >= 101:
#     print("INVALID marks")
# elif marks >= 90:
#     print("A grade")
# elif marks >= 70:
#     print("B grade")
# elif marks >= 40:
#     print("C grade")
# elif marks == 35:
#     print("Just pass")
# else:
#     print("Fail")

## calculator using if elif

# operator = input("Enter a operator ( + , - , *, % , /, // ) :")
# num1 = int(input("enter the 1st value :"))
# num2 = int(input("enter the 2nd value :"))

# if operator == '+':
#     result = num1 + num2
#     print(result)
# elif operator == '-':
#     result = num1 - num2
#     print(result)
# elif operator == '*':
#     result = num1 * num2
#     print(result)
# elif operator == '%':
#     result = num1 % num2
#     print(result)
# elif operator == '/':
#     result = num1 / num2
#     print(result)
# elif operator == '//':
#     result = num1 // num2
#     print(result)
# else :
#     print("you have entered a wrong operator")

# choice = int(input("Enter your choice :"))
# match choice:
#     case 1:
#         print("Check balance")
#     case 2:
#         print("Deposit money")
#     case 3:
#         print("Exit")
#     case _:
#         print("Invalid choice")

# print("#######  MENU  #######")
# print("BILAL biryani : 1")
# print("ALLU biryani : 2")
# print("Chicken biryani : 3")
# print("Roast biryani : 4")
# order = int(input("Place your order :"))
# match order :
#     case 1:
#         print("Bilal biryani")
#     case 2:
#         print("Allu biryani")
#     case 3:
#         print("Chicken biryani")
#     case 4:
#         print("Roast biryani")
#     case _:
#         print("Invalid order")

##########  LOOPS   ###########
####  FOR LOOP  ####
# for i in range(6):
#     print("praveen lover boy")
# for i in reversed(range(1 , 10)):
#     print(i)

##### Table using for loop ######
# n = int(input("Enter the number to print table :"))
# for i in range(1, 11):
#     res = i*n
#     print(n, "*", i, "=", res)

# for i in range(6):
#     print("*" *i)

# for i in range(7, 0, -1):
#     print("*" * i)

# for i in range(5):
#     print("******")

# for i in reversed(range(6)):
#     for j in range(1 , i+1):
#         print(j, end = " ")
#     print()

# for i in range(6):
#     print(" " * (5-i)+ "*" * i)

# for i in range(1, 5):
#     if i == 1 or i == 4:
#         print("1 2 3 4")
#     else:
#         print("1     4")