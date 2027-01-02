def ChkNum(No):
    if No > 0:
        print("Positive Number")
    elif No < 0:
        print("Negative Number")
    else:
        print("Zero")

def main():
    a = int(input("Enter a number : "))
    chk = ChkNum(a)

if __name__ == "__main__":
    main()