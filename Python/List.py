'''marks=[98.2,89.2,97.1,99.6,65.6,89.9]
print(marks)
print(marks[3])
print(len(marks))

student= ["Vidya",23,"Pune",3.14]
print(student)
print(type(student))'''

'''marks=[98.2,89.2,97.1,99.6,65.6,89.9]
marks.append(65)
print(marks)
marks.sort()
print(marks)
marks.reverse()
marks.insert(1,5)
print(marks)'''

##WAP To ask the user to enter namesof their three fev movie and store them in a list
'''
movies=[]
movie1=input("Enter 1st Movie: ")
movie2=input("Enter 2nd Movie: ")
movie3=input("Enter 3rd Movie: ")

movies.append(movie1)
movies.append(movie2)
movies.append(movie3)

print(movies)'''


##WAP to check if a list contain a palindromeof element
'''list1 = [1,2,3]
list2=[3,2,1]

copy_list= list1.copy()
copy_list.reverse()

if(copy_list==list2):
    print("List Is Palindrome")
else:
    print("List Is Not Palindrome")'''

##Store The Above Value in a list and sort them from "A" to "D"
'''
list=["C","D","A","A","B","B","A"]
list.sort()
print(list)'''

##add an element at last

'''fruits = ["Mango","Papaya","Banana"]
fruits.append("Gauva")
print("After Append",fruits)'''

##Insert An Element

'''num =[10,20,30]
num.insert(3,22)
print(num)'''

##extend List
'''num =[10,20,30]
num1 =[10,20,30]
num.extend(num1)
print(num)'''

##Remove element
'''fruits=['Mango', 'Papaya', 'Banana', 'Gauva']
fruits.remove('Mango')
print(fruits)'''

##pop method
'''num= [10, 20, 30, 10, 20, 30]
num.pop(2)
print(num)'''

##clear
'''num=[10, 20, 30, 10, 20, 30]
num.clear()
print(num)'''

##index
'''num=['10', '20', '30', '10', '20', '30']
pos=num.index('20')
print(pos)'''

##count
nums = [1, 2, 3, 2, 4, 2]
print("Count of 2:", nums.count(2))

##sort
marks = [78, 56, 89, 45, 90]
marks.sort()
print("Sorted list:", marks)

##reverse
names = ["Asha", "Raj", "Kiran"]
names.reverse()
print("Reversed list:", names)

##coy
a = [1, 2, 3]
b = a.copy()
b.append(4)
print("Original:", a)
print("Copy:", b)

##combine exampple
numbers = [10, 20, 30]
numbers.append(40)
numbers.insert(1, 15)
numbers.extend([50, 60])
numbers.remove(30)
numbers.sort(reverse=True)
print("Final list:", numbers)