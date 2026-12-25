Div = lambda X : (X % 5 == 0)

def main():

    A = int(input("Enter a number : "))

    d = Div(A)

    print(d)

if __name__ == "__main__":
    main()