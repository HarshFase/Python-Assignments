def ChkNum(No):
    if (No % 2 == 0):
        print("Even number")
    else:
        print("Odd number")

def main():
    x = int(input("Enter a number : "))
    y = ChkNum(x)

if __name__ == "__main__":
    main()