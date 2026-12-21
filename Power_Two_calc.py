def Square(a):

    Result = 0
    Result = a * a

    return Result

def main():

    x = int(input("Enter a number : "))

    sq = Square(x)

    print("Square is : ",sq)

if __name__ == "__main__":
    main()