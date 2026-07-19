'''def sum():
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    n=int(input(''enter options:
                1.add
                2.sub
                3.mul''))
    if n==1:
        print(a+b)
    elif n==2:
        print(a-b)
    else:
        print(a*b)
sum()'''

'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
while True:
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    n=int(input(''enter options:
                    1.add
                    2.sub
                    3.mul''))
    if n==1:
        add()
    elif n==2:
        sub()
    elif n==3:
        mul()'''

#splitbill()
'''def splitbill():
    a=int(input("enter friends:"))
    b=int(input("enter amount:"))
    print("perhead bill is:",b//a)
splitbill()

def splitbill():
    a=int(input("enter friends:"))
    b=int(input("enter amount:"))
    print("perhead bill is {}:".format(b//a))
    print(f"perhead bill is {b//a}")
splitbill()

def splitbill():
    a=int(input("enter friends:"))
    b=int(input("enter amount:"))
    c=b//a
    print("perhead bill is {}".format(c))
    print(f"perhead bill is {c}")
splitbill()'''

while True:
    a=500
    card="l"
    n=input("enter card:")
    if n=="l":
        print("welcome sai")
        m=int(input("enter password:"))
        if m==143:
            print("1.balance\n 2.withdraw\n")
            s=int(input("pick option:"))
            if s==1:
                print("balance",a)
            elif s==2:
                r=int(input("enter withdraw amount:"))
                b=a-r
                print(r)
                print("remaining amount:",b)
        else:
            print("invalid")
    else:
        print("invalid")
