#1 Write a C program to find maximum between two numbers.

# num1 = int(input("Enter a number: "))
# num2 = int(input("Enter another number: "))

# if num1 > num2:
#     print("max = ", num1)
# elif num1 == num2:
#     print("The numbers are equal")    
# else:
#     print("max = ", num2)

# -----------------------2------------------------------------
# Write a C program to find maximum between three numbers.

# n1 = int(input("Enter a number: "))
# n2 = int(input("Enter 2nd number: "))
# n3 = int(input("Enter 3rd number: "))

# if n1 > n2 and n1 > n3:
#     print("max = : ", n1)
# elif n2 > n1 and n2 > n3:
#     print("max = ", n2)
# else:
#     print("max = ", n3)   

# -------------------------3--------------------------     
# Write a C program to check whether a number is negative, positive or zero.

# n = int(input("enter a number : "))

# if n < 0:
#     print("negative")
# elif n > 0:
#     print("positive")
# else:
#     print("0")   

# -------------------------4--------------------------
# Write a C program to check whether a number is divisible by 5 and 11 or not.

# n = int(input("enter a number : "))

# if n % 5 == 0 and n % 11 == 0:
#     print("Divisible")
# else:
#     print("Not Divisible")

# ---------------------------5-----------------------------

# Write a C program to check whether a number is even or odd.

# n = int(input("enter a number : "))

# if n % 2 == 0:
#     print("even")
# else:
#     print("odd")  
# --------------------------6--------------------------------
#   Write a C program to check whether a year is leap year or not.

# year = int(input("enter a number : "))

# if year % 4 == 0 and year % 100 == 0 and year % 400 == 0:
#     print("Its a Leap Year")
# else:
#     print("Its not a Leap Year")    
# -----------------------------7------------------------------
# Write a C program to check whether a character is alphabet or not.

# ch = input("Enter a character : ")

# if "A" <= ch <= "Z" or "a" <= ch <= "z":
#     print("Alphabet")
# else:
#     print("Not a Alphabet")    
# -----------------------------8----------------------------
# Write a C program to input any alphabet and check whether it is vowel or consonant.

# ch = input("enter a character : ")

# if ch == "a" or ch == "A" or ch == "e" or ch == "E" or ch == "i" or ch == "I" or ch == "o" or ch == "O" or ch == "u" or ch == "U":
#     print("Vowel")
# else:
#     print("consonent")    
# -------------------------------9---------------------------
# Write a C program to input any character and check whether it is alphabet, digit or special character.

# ch = input("enter a character : ")

# if "A" <= ch <= "Z" or "a" <= ch <= "z":
#     print("Alphabet")
# elif "0" <= ch <= "9":
#     print("Digit")
# else:
#     print("Special Character")  
# -------------------------10--------------------------
# Write a C program to check whether a character is uppercase or lowercase alphabet.    

# ch = input("enter a character : ")

# if "A" <= ch <= "Z":
#     print("uppercase") 
# elif "a" <= ch <= "z":
#     print("lowercase") 
# -----------------------11---------------------------
# Write a C program to input week number and print week day.

# wn = int(input("Enter a week number : "))

# if wn == 1:
#     print("Saturday")
# elif wn == 2:
#     print("Sunday")    
# elif wn == 3:
#     print("Monday")    
# elif wn == 4:
#     print("Tuesday")    
# elif wn == 5:
#     print("Wednesday")    
# elif wn == 6:
#     print("Thursday")
# elif wn == 7:
#     print("Friday")
# else:
#     print("This is not a week day")        
# -----------------------------------13------------------------------

# Write a C program to count total number of notes in given amount.

# amount = int(input("Enter an amount: "))

# if amount >= 1000:
#     print("1000 taka notes = ", amount // 1000)
#     amount = amount % 1000
# if amount >= 500:
#     print("500 taka notes = ", amount // 500)
#     amount = amount % 500    
# if amount >= 100:
#     print("100 taka notes = ", amount // 100)
#     amount = amount % 100    
# if amount >= 50:
#     print("50 taka notes = ", amount // 50)
#     amount = amount % 50    
# if amount >= 20:
#     print("20 taka notes = ", amount // 20)
#     amount = amount % 20    
# if amount >= 10:
#     print("10 taka notes = ", amount // 10)
#     amount = amount % 10    
# if amount >= 5:
#     print("5 taka notes = ", amount // 5)
#     amount = amount % 5    
# if amount >= 2:
#     print("2 taka notes = ", amount // 2)
#     amount = amount % 2
# if amount >= 1:
#     print("1 taka notes = ", amount // 1)
#     amount = amount % 1
# -------------------------------15-------------------------------
#Write a C program to input all sides of a triangle and check whether triangle is valid or not.


# first_side = int(input("Enter first side : "))
# second_side = int(input("Enter 2nd side : "))
# third_side = int(input("Enter 3rd side : "))

# if first_side + second_side > third_side and first_side + third_side > second_side and third_side + second_side > first_side and first_side > 0 and second_side > 0 and third_side > 0:
#     print("Valid Triangle")
# else:
#     print("Invalid triangle")  
# --------------------------------14-------------------------------

# Write a C program to input angles of a triangle and check whether triangle is valid or not.

# angle1 = int(input("Enter an angle : "))
# angle2 = int(input("Enter 2nd angle : "))
# angle3 = int(input("Enter 3rd angle : "))

# if angle1 > 0 and angle2 > 0 and angle3 > 0 and angle1 < 180 and angle2 < 180 and angle3 < 180 and  angle3 + angle2 + angle1 == 180:
#     print("Valid Triangle")
# else:
#     print("Invalid Triangle")     
# ------------------------------------16---------------------------

# Write a C program to check whether the triangle is equilateral, isosceles or scalene triangle.

# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))

# if a == b and b == c and c == a:
#     print("Equilateral Traiangle")
# elif a == b or b == c or c == a:
#     print("Isosceles Triangle")
# else:
#     print("Scalene Triangle")  
# -------------------------------17---------------------------
  
# Write a C program to find all roots of a quadratic equation

# ------------------------------18-----------------------------
# Calculate Profit or Loss

# amount = int(input("enter amount : "))
# price = int(input("Price : "))

# if price > amount:
#     print("Profit!")
# elif price < amount:
#     print("Loss!")
# else:
#     print("Transaction is break-even")
# ----------------------------19-----------------------
#     Write a C program to input marks of five subjects Physics, Chemistry, Biology,       Mathematics and Computer. Calculate percentage and grade according to following:
# Percentage >= 90% : Grade A
# Percentage >= 80% : Grade B
# Percentage >= 70% : Grade C
# Percentage >= 60% : Grade D
# Percentage >= 40% : Grade E
# Percentage < 40% : Grade F

# physics = int(input("physics : "))
# Chemistry = int(input("Chemistry : "))
# Biology = int(input("Biology : "))
# Math = int(input("Math : "))
# Ict = int(input("Ict : "))
# Oop = int(input("Oop : "))

# total = physics + Chemistry + Biology + Math + Ict + Oop

# Percentage = (total/600)*100

# if Percentage >= 90:
#     print("Grade : A")
# elif Percentage >= 80:
#     print("Grade : B")
# elif Percentage >= 70:
#     print("Grade : C")
# elif Percentage >= 60:
#     print("Grade : D")
# elif Percentage >= 50:
#     print("Grade : E")
# else:
#     print("Grade : F")    

# --------------Largest number among 4 numbers using ternery operator-----------------

# a = int(input("a : "))
# b = int(input("b : "))
# c = int(input("c : "))
# d = int(input("d : "))

# x = (a if a > b and a > c and a > d else b if b > a and b > c and b > d else c if c > b and c > a and c > d else d)

# print(x)


























