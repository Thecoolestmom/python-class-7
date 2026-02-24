b=input("enter your medical course y/n")
if b=="y":
    print("you are allowed")
else:
    a=int(input("enter the attendance of students"))
    if a>75:
        print("you are allowed")
    else:
        print("BANNED!")



#activity 2
c=int(input("input the no of units"))
if c<50:
    amount=c*2.60
    extracharge=25
elif c<=100:
    amount=130+((c-50)*3.25)
    extracharge=35
elif c<=200:
    amount=130+162.50+((c-100)*5.23)
    extracharge=45
else:
    amount=130+162.50+526+((c-200)*8.45)
    extracharge=75
total=amount+extracharge
print(total)
