def Area(L , B):

    area = 0
    area = L * B

    return area

def main():

    a = int(input("Enter Length : "))
    b = int(input("Enter Width : "))

    area = Area(L = a, B = b)

    print("Area of Rectangle is : ",area)

if __name__ == "__main__":
    main()