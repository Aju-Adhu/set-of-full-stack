stud={101:"rahul",102:"manu",103:"rohan",104:"niya"}
print(stud)
for key in stud:
    print(key,stud[key])


rollnum=[]
names=[]
for rnum in stud:
    rollnum.append(rnum)
    names.append(stud[rnum])
print("rollnum list:",rollnum)
print("name list",names)
