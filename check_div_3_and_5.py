def Division(a):

    if(a % 3 == 0) and (a % 5 == 0):
        print("Divisible by 3 and 5")

    else:
        print("Not divisible by 3 and 5")

def main():

    x = int(input("Enter a number : "))

    div = Division(x)


if __name__ == "__main__":
    main()