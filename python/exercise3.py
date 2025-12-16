lst=eval(input("Enter the values in list format:"))
print(lst)
for n in lst:
    if n%5==0:
        lst.remove(n)
print("list without multiples of 5",lst)