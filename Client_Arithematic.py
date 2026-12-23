import Arithematic as AR

def main():

    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))

    sum = AR.Addition(a , b)
    print("Addition is : ",sum)

    sub = AR.Subtraction(a , b)
    print("Subtraction is : ",sub)

    mult = AR.Multiplication(a , b)
    print("Multiplication is : ",mult)

    div = AR.Division(a , b)
    print("Division is : ",div)

if __name__ == "__main__":
    main()