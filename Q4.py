# program which takes a no. and prints a cube of that no.

def cube(num):
    return num*num*num

def main():
    no=int(input("enter the number for cube :"))
    ret=cube(no)
    print("the cube of",no," is",ret)

if __name__=="__main__":
    main()   