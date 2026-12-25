Largest = lambda A , B , C : max (A , B , C)

def main():

    x = int(input("Enter first number : "))
    y = int(input("Enter second number : "))
    z = int(input("Enter third number : "))

    L = Largest(x , y , z)

    print("Largest number is : ",L)

if __name__ == "__main__":
    main()