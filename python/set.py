s1={}
s2=set()
print(s1,type(s1))
print(s2,type(s2))
users={"manu","rahul","reiz"}
print(users)
users.add("geeta")
print("after addition",users)
users.remove("reiz")
print("after removal",users)
users.clear()
print("after clear",users)
marks={25,35,67,87,56}
print(marks)
L=[1,2,3,5,6,1,2]
S=set(L)
L=list(S)
print("updated list",L)