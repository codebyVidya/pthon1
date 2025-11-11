'''marks = int(input("Enter Marks:"))
if(marks <= 90):
    print("A")
elif( marks >= 80 and marks < 90):
    print("B")    
elif(marks >= 70 and marks < 80 ):
    print("C")
else:
    print("FAIL")'''


##Practice 
A = int(input("A:"))
G = input("M/F:")

if((A==1 or A==2)and G == "M"):
    print("Fee Is 100")
elif(A==3 or A==4 or G == "M"):
    print("Fee Is 200")
elif(A == 5 and G=="M"):
    print("Fee is 300")
else:
    print("No Fee")    

