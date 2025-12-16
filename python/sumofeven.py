limit=int(input("enter the limit ="))
even=0
odd=0
for i in range(2,limit+1,2):
    print(i)
    even+=i
print("even",even)   
for i in range(1,limit+1,2):
    print(i)
    odd+=i
print("odd",odd)