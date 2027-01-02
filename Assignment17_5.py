def CheckPrime(N):
    if N <= 1:
        print("Not a prime number")
    else:
        for i in range(2 , N):
            if N % i == 0:
                print("Not a prime number")

                break
        else:
            print("It is Prime Number")

def main():
    a = int(input("Enter a number : "))
    even = CheckPrime(a)

if __name__ == "__main__":
    main()