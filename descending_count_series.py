def Descending(A):

    for i in range(A , 0 , -1):
        print(i)

def main():

    y = int(input("Enter a number : "))

    x = Descending(y)

if __name__ == "__main__":
    main()