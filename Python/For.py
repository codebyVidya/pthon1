'''list =[10,20,30,40]

for num in list:
    print(num)


str = "Vidya Kokate"

for char in str:
    print(char)

##Print elementof the follwing list using a loop

num = [1,4,9,16,25,36,49,64,81,100]
for val in num:
    print(val)'''


##Search for a num x in this tuple using loop

tup =(1,4,9,16,25,36,49,64,81,100)
x = 49

indx=0
for val in tup:
    if(val == x ):
        print("number found at indx", indx)
    indx += 1





for i in range(5):   ##Range(start)
    print(i)


for i in range(1,4): ##range(start,stop)
    print(i)

for i in range(2,10,2):#range(start,stop,step)

    print(i)


for i in range(2,100,2):#range(start,stop,step)
    print(i)



##print 1 to 100

for i in range(1,101):
    print(i)


##print no 100 to 1

for i in range(100,0,-1):
    print(i)


##print a multiplication of a number
n = int(input("Enetr Num:"))
for i in range(1,11):
    print(n*i)


##WAPto find factorial of first n number

n= 5
fact=1
for i in range(1,n+1):
    fact *= i
    print("Factorial =",fact)