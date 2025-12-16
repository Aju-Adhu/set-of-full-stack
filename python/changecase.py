s=input("enter any string")
ns=""
for i in s:
    if i.islower()==True:
        ns=ns+i.upper()
    else:
        ns=ns+i.lower()
print(ns)