Odd = lambda A : (A % 2 != 0)

def main():

    x = int(input("Enter a number : "))

    O = Odd(x)

    print(O)

if __name__ == "__main__":
    main()