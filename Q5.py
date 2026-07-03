# program which will except a no. and check it is divisible by  3 and 5 

def chkdiv(num):
    return num%3==0 and num%5==0

def main():
    no=int(input("enter the number to check weather it is divisible by 3 and 5 :"))
    ret=chkdiv(no)
    if ret == True:
        print("the number is divisible by 3 and 5 ")
    else:
        print("the number is not divisible by 3 and 5 ")    

if __name__=="__main__":
    main()   