##print 1 to 5
'''i=1
while i<=5 :
    print("Hello")
    i+=1'''

##Print number 1 To 100

'''i = 1
while i<=100 :
    print(i)
    i+=1'''

##Print number 100 To 1

'''i= 100
while i>=1 :    
    print(i)
    i-=1'''

##Print The Multiplication table of a num

'''n= int(input("Enter No:"))
i=1
while i<=10:
    print(n*i)
    i+=1'''


##Print The Elements of the following list using loop [1,4,9,16,25,36,49,64,81,100]

'''list = [1,4,9,16,25,36,49,64,81,100]

idx=0
while idx <=len(list)-1 :
    print(list[idx])
    idx += 1'''


##search or a number x in this tuple using  loop [1,4,9,16,25,36,49,64,81,100]
'''tuple = (1,4,9,16,25,36,49,64,81,100)

x = 36
i = 0
while i<len(tuple):
    if(tuple[i] == x):
        print("Found index at",i)
    i+=1'''

##WAP sum of first n natural number
 
n = 6
sum = 0 
i = 1

while i <= n:
    sum+=i
    i+= 1
    print("The Sum =",sum)
   


##Factorial

n = 4
fact = 1 
i = 1

while i <= n:
    fact*=i
    i+= 1
    print("The factorial =",fact)
   