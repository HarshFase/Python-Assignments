Mini = lambda A , B : A if A < B else B

def main():

    X = int(input("Enter first number : "))
    Y = int(input("Enter second number : "))

    Mi = Mini(X , Y)

    print("Minimum is : ",Mi)

if __name__ == "__main__":
    main()