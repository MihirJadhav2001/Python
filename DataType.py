# 1)Immutable DataTypes:
# strings :
name="vedant"
print(name)
type(name)

# int :
num1=10
print(num1)
type(num1)

# Float :
num2=9.5
print(num2)
type(num2)

# Boolean :
Bool1=True
print(Bool1)
type(Bool1)

# Tuple : 
T1=(1,2,3,9.5,"hi",(1.1,1.2,1.3))
print(T1)
type(T1)

# complex :
c1=1+2j
print(c1)
type(c1)

# 2)Mutable Data Types :
# list :
list1=[1,2,3,False,[4,5,6],"Apple"]
print(list1)
type(list1)

# sets :
set1={1,2,3,4,5}
print(set1)
type(set1)

# Dictionary :
dict1={"name":"vedant","num1":12}
print(dict1)
type(dict1)

# Indexing on Data Type:
str1="Python"
print(str1)
print(str1[0])
print(str1[1])
print(str1[2])
print(str1[3])
print(str1[4])
print(str1[5])

l1=[10,20,30,40,50]
print(l1[3])

l2=["OM",True,17,[1,2,3],20]
print(l2[3])
print(l2[3][1])

dict1={
    "name":"OM",
    "age":25,
    "qualification":"BTech",
    "Married":False,
    "Fruits":["Mango","Apple"],
    "Activities":{
        "location":"panvel",
        "hobbies":["Roming","scrolling","Talkative"]
    }
}
print(dict1)

print(dict1["qualification"])
print(dict1["Fruits"])
print(dict1["Fruits"][1])
print(dict1["Activities"])
print(dict1["Activities"]["location"])
print(dict1["Activities"]["hobbies"])

# Mutable and Immutable:
str2="python"
#print(str2)
#str2[0]="w"
str2="Java"
print(str2)

l1=[1,2,3]
l2=l1
#print(l1)
#print(l2)
l1="hello"
print(l1)
print(l2)

l1=[1,2,3]
l2=l1
l1[0]=33
print(l1)
print(l2)
 
