from functools import reduce

Product = lambda A , B : A * B

def main():
    Data = []
    print("Enter the elements :")
    for i in range(4):
        n = int(input())
        Data.append(n)
    print("Entered elements : ",Data)

    pro = reduce(Product , Data)
    print("Product of all elements is : ",pro)

if __name__ == "__main__":
    main()