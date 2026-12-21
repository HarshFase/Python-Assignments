def Cube(a):

    result = 0
    result = a * a * a

    return result

def main():

    x = int(input("Enter a number : "))

    cube = Cube(x)

    print("Cube is : ",cube)

if __name__ == "__main__":
    main()