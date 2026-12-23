def DigitCount(A):

    count = 0

    while A > 0:
        A = A // 10
        count = count + 1

    return count

def main():

    x = int(input("Enter a number : "))

    dc = DigitCount(x)

    print("Total number digits : ",dc)

if __name__ == "__main__":
    main()