def binary(N):

    if N == 0:
        print("Binary equivalent is : 0")
    else:
        b = ""
        while N > 0:
            a = N % 2
            b = str(a) + b
            N = N // 2
        print("Binary Equivalent : ",b)

def main():

    N = int(input("Enter a number : "))

    A = binary(N)

if __name__ == "__main__":
    main()