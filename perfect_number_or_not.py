def Perfect(N):

    sum = 0

    for i in range(1 , N):
        if N % i == 0:
            sum = sum + i 

    if sum == N:
        print("Perfect Number")
    else:
        print("Not Rerfect")

def main():

    A = int(input("Enter a number : "))

    Perfect(A)

if __name__ == "__main__":
    main()