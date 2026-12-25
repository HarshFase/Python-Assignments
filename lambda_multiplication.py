Mult = lambda A , B : A * B

def main():

    x = int(input("Enter first number : "))
    y = int(input("Enter second number : "))

    mult = Mult(x , y)

    print("Multiplication is : ",mult)

if __name__ == "__main__":
    main()