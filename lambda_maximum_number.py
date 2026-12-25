Max = lambda a , b : a if a > b else b

def main():

    x = int(input("Enter first number : "))
    y = int(input("Enter second number : "))

    m = Max(a = x , b = y)

    print("Maximum is : ",m)

if __name__ == "__main__":
    main()