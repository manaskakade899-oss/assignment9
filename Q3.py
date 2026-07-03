# program which takes a no. and prints a sq of that no.

def square(num):
    return num*num

def main():
    no=int(input("enter the number for square :"))
    ret=square(no)
    print("the square of",no," is",ret)

if __name__=="__main__":
    main()   