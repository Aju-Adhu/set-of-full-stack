num_list=[]
n=int(input("how many values you want to enter"))
for i in range(n):
    ele=int(input("Enter the value"))
    num_list.append(ele)
print("List created:",num_list)
num_list.sort()
print("Soted list",num_list)