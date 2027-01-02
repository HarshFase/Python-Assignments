def StarTriangle(n):
    for i in range(n , 0 , -1):
        print(" * " * i)

def main():
    x = int(input("Enter a number : "))
    StarTriangle(x)

if __name__ == "__main__":
    main()