def Summation(a):

    Result = 0

    for i in range(1,a+1):

        Result = Result + i

    return Result

def main():

    x = int(input("Enter a number : "))

    sum = Summation(x)

    print("Sum of first natural numbers is : ",sum)

if __name__ == "__main__":
    main()