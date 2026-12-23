def DigitSum(A):

    sum = 0

    while A > 0:
        digit = A % 10
        sum = sum + digit
        A = A // 10

    return sum

def main():

    x = int(input("Enter a number : "))

    ds = DigitSum(x)

    print("Sum of digits is : ",ds)

if __name__ == "__main__":
    main()