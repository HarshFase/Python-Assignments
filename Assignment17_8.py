def Display(a):
    for i in range(1 , a + 1):
        for j in range(1 , i + 1):
            print(j , end = " ")
        print()

def main():
    y = int(input("Enter a number : "))
    Display(y)

if __name__ == "__main__":
    main()