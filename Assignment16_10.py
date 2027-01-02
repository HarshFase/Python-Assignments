def Chklen(a):
    x = len(a)
    return x

def main():
    a = input("Enter a word : ")
    b = Chklen(a)
    print("Length of given words is : ",b)

if __name__ == "__main__":
    main()