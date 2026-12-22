def factorial(a):

    Result = 1

    for i in range(1, a + 1):

        Result = Result * i

    return Result

def main():

    x = int(input("Enter a number : "))

    f = factorial(x)

    print("Factorial is : ",f)

if __name__ == "__main__":
    main()