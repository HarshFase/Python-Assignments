def reverse(A):

    rev = 0 

    while A > 0:
        r = A % 10
        rev = rev * 10 + r
        A = A // 10

    return rev

def main():

    y = int(input("Enter a number : "))

    rv = reverse(y)

    print("Reverse is : ",rv)

if __name__ == "__main__":
    main()