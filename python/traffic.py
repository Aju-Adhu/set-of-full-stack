speed=float(input("enter the speed"))
if speed<= 70:
    print("no fine")
else :
    exc_speed = speed - 70
    points = exc_speed//5
    
if points <=5:
    print("fine 5000 rs")
elif points>5 and points<=10:
    print("fine 10000 rs")
elif points<=15:
   print("fine 25000 rs")
else:
   print("suspended")       



    