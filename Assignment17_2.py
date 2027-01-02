def Display(No):
    for i in range(No):
        print(" * " * No)

def main():
    x = int(input("Enter a number : "))
    Display(x)

if __name__ == "__main__":
    main()