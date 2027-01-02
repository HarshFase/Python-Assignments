def Display(x):
    for i in range(x):
        print("*" , end=" ")

def main():
    y = int(input("Enter a number : "))
    z = Display(y)

if __name__ == "__main__":
    main()