def SumDigit(a):
    total = 0

    while a > 0:
        digit = a % 10
        total += digit
        a //= 10
    return total

def main():
    x = int(input("Enter a number(s) : "))
    y = SumDigit(x)
    print("Addition of digits is : ",y)

if __name__ == "__main__":
    main()