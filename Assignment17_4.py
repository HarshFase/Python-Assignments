def AddFactors(N):
    total = 0
    for i in range(1 , N):
        if (N % i == 0):
            total += i
    return total

def main():
    x = int(input("Enter a number : "))
    af = AddFactors(x)
    print("Addition of factors is : ",af)

if __name__ == "__main__":
    main()