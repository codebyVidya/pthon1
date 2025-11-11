'''dict ={
    "name " : "Vidya",
    "cgpa"  :9,
    "Marks" :[92,98,89]
}
print(type(dict))'''

##Neasted Dictionary

'''student= {
    "name" : "Vidya",
    "Subject":{
        "Maths " : 99,
        "Biology" : 89,
        "Physics " :67

    }
}
print(student)'''

'''dict ={
    "table":["a Piece Of Furniture",
             "List & fact and figure"],
    "cat":"a small animal"
}
print(dict)'''

##WAP To Store Marks Of 3 Subjectfrom the user and store them in a dictionary satartb with an empty dictionary and add one by one use subject nae as key and marks as value

marks ={}

x=int(input("Enter Phy Marks"))
marks.update({"phy":x})

y=int(input("Enter Phy Marks"))
marks.update({"Maths":y})

z=int(input("Enter Phy Marks"))
marks.update({"Chem":z})

print(marks)


