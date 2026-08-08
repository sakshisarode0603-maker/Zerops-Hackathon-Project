import math

def add(num1, num2):
    return sum([num1, num2])

def subtract(num1, num2):

    difference = num1 - num2
    
    return difference

def multiply(num1, num2):

    product = num1 * num2

    return product

def divide(num1, num2):

    try:
    
      quotient = num1 / num2

      return quotient

    except ZeroDivisionError:
      print("You can't divide with 0")



def power(num1, num2):

    if num1 == 0 and num2 == 0:
       return "0^0 is indeterminate in mathematics."

    else:

      result = num1 ** num2

      return result


def square_root(num1):
    try:

       return math.sqrt(num1)

    except:
       print("Use non negative number")


def factorial(num1):
    try:

     factorial = 1

     for i in range(1, num1 + 1):
        factorial *= i

     return factorial

    except:
       print("You can't enter negative value")




print("========== Calculator ==========")

enter_choice = int(input("1. Add,2. Subtract,3. Multiply,4. Divide,5. Power,6. Square Root,7. Factorial,8. Exit"))

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))



while enter_choice < 8:

  if enter_choice == 1:
    print(add(num1, num2))

  elif enter_choice == 2:
    print(subtract(num1, num2))

  elif enter_choice == 3:
    print(multiply(num1, num2))

  elif enter_choice == 4:
    print(divide(num1 , num2))

  elif enter_choice == 5:
    print(power(num1, num2))

  elif enter_choice == 6:
    print(square_root(num1))

  elif enter_choice == 7:
    print(factorial(num1))

  else:
    print("Incorrect Input ")

  break
