def CheckPrime(A):
    if A <= 1:
        print("Not a prime number")

    else:
        for i in range(2 , A):
            if A % i == 0:
                print(" Not a prime number")

                break
        else:
            print("Prime Number")

def main():

    a = int(input("Enter a number : "))

    even = CheckPrime(a)

if __name__ == "__main__":
    main()