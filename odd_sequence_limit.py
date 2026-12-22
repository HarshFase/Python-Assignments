def CheckEven(A):

    for i in range(1, A + 1, 2):

        print(i)

def main():

    x = int(input("Enter a number : "))

    ce = CheckEven(x)

if __name__ == "__main__":
    main() 