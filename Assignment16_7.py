def ChkDiv(a):
    if (a % 5 == 0):
        return True
    else:
        return False

def main():
    b = int(input("Enter a number : "))
    x = ChkDiv(b)
    print(x)

if __name__ == "__main__":
    main()