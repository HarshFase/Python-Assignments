def factorial(b):
    result = 1
    for i in range(1 , b + 1):
        result *= i
    return result

def main():
    x = int(input("Enter a number : "))
    fact = factorial(x)
    print("Factorial of given number is : ",fact)

if __name__ == "__main__":
    main()