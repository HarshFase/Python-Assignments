def Palindrome(A):

    temp = A
    rev = 0

    while A > 0:
        r = A % 10
        rev = rev * 10 + r
        A = A // 10

    if temp == rev :
        print("Palindrome")
    else:
        print("Non Palindrome")

def main():

    x = int(input("Enter a number : "))

    p = Palindrome(x)

if __name__ == "__main__":
    main()