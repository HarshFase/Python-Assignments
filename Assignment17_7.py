def Display(a):
    for i in range(a):
        for j in range(1 , a + 1):
            print(j , end = " ")
        print()

def main():
    x = int(input("Enter a number : "))
    Display(x)

if __name__ == "__main__":
    main()