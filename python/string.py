text=input("enter a string")
for i in text:
   print(i)
for i in range(len(text)-1,-1,-1):
   print(text[i])
print("index=",i,"i=",text[i])