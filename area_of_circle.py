def Area(R , pi = 3.14):

    area = 0
    area = pi * (R * R)

    return area

def main():

    r = int(input("Enter radius of Circle : "))

    area = Area(R = r)

    print("Area of Circle is : ",area)

if __name__ == "__main__":
    main()