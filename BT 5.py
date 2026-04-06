a=int(input('nhập vào số : '))
b=int(input('nhập vào số : '))
c=int(input('nhập vào số : '))
if a<=b<=c :
    print(f"{a} là số nhỏ nhất")
elif b<=a<=c :
    print(f"{b} là số nhỏ nhất")
else :
    print(f"{c} là số nhỏ nhất")