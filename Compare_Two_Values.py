def ChkGreater(a , b):
    if(a > b):
        print(a,"is greater")

    elif(b > a):
        print(b,"is greater")

    else:
        print("Both numbers are equal")

def main():

    x = int(input("Enter ypur first number : "))
    y = int(input("Enter your second number : "))

    ChkGreater(x , y)

if __name__ == "__main__":
    main()