lst=eval(input("Enter the values in list format:"))
print(lst)
i=0
while i<len(lst):
    if lst[i]%5==0:
        lst.pop(i)
    else:
        i+=1
print(lst)
n=len(lst)
for i in range(n//2):
    t=lst[i]
    lst[i]=lst[n-i-1]
    lst[n-i-1]=t
print(lst)
s=0
for i in range(len(lst)):
    if lst[i]%2==0:
        s+=lst[i]
print(s)
