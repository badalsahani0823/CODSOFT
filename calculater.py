print("*******welcome to calculator********")
number1 =int(input("enter the first number you want operation"))
choice = input("ente the operation you want ")
number2 = int(input("enter the second number you wanr operation"))

def calculator():
    
    
    if choice=="+":
        add()
    elif choice =="-":
        substract()
    elif choice == "*":
        multiplication()
    elif choice == "/":
        division()
    
    else:
        print("you choice wrong button that not define")

def add():
   print( number1+number2)

def substract():
    print( number1-number2)


def multiplication():
   print( number1*number2)


def division():
    if number2 == 0:
       print("division by zero is not define")
    else:
        print( number1/number2)

calculator()

              