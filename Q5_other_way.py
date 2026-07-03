# program which will except a no. and check it is divisible by  3 and 5 

def chkdiv(num):
    return num%3==0 , num%5==0

def main():
    no=int(input("enter the number to check weather it is divisible by 3 and 5 :"))
    ret1,ret2=chkdiv(no)

    if ret1 == True and ret2==True:
        print("the number is divisible by 3 and 5 BOTH ")
    elif ret1==True:
        print("the number is divisible by 3 ONLY")
    else:
        print("the number is divisible by 5 ONLY ")    
           

if __name__=="__main__":
    main()   