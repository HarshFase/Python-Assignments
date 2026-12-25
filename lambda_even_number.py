Even = lambda A : (A % 2 == 0)

def main():

    x = int(input("Enter a number : "))

    E = Even(x)

    print(E)

if __name__ == "__main__":
    main()