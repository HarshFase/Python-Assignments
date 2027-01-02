def Add(x , y):
    sum = 0
    sum = x + y
    return sum

def main():

    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))

    add = Add(a , b)

    print("Addition is : ",add)

if __name__ == "__main__":
    main()