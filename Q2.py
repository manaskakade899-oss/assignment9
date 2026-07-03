# program which has a function chkgreater()which takes i/p as 2 no.s and tell which is greater

def chkgreater(no1,no2):
    if no1>no2:
        return no1," is greater than ",no2
    else:
        return no2," is greater than ",no1

def main():
    no1=int(input("enter 1st no. :"))
    no2=int(input("enter 2nd no. :"))
    ret=chkgreater(no1,no2)
    print(ret)

if __name__=="__main__":
    main()            
