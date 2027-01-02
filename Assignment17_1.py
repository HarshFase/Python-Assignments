from Arithmetic import *

def main():

    x = int(input("Enter first number : "))
    y = int(input("Enter second number : "))

    add = Add(x , y)
    print("Addition is : ",add)

    sub = Sub(x, y)
    print("Subtraction is : ",sub)

    mult = Mult(x , y)
    print("Multiplication is : ",mult)

    div = Div(x , y)
    print("Division is : ",div)

if __name__ == "__main__":
    main()