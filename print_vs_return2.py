def Add(a , b):
    result = 0
    result = a + b
    return result

def main():
    x = int(input("Enter first number : "))
    y = int(input("Enter second number : "))

    ans = Add(x , y)
    print("Addition is : ",ans)

if __name__ == "__main__":
    main()