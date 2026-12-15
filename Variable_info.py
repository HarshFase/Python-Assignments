from sys import getsizeof
def Display():
    a = input("Enter your number : ")
    print(type(a))
    print(id(a))
    print(getsizeof(a))

if __name__ == "__main__":
    Display()