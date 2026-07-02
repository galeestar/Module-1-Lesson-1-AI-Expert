#variable
num1=25
num2=10
sum=num1+num2
print(sum)

#datatype
#string datatype: a set of string
#integer: whole number
#float: fractional value
#boolean: true false
name=input("Name: ")
age=int(input("Age: "))
weight=float(input("Weight="))
print(name)
print(age)
print(weight)

#conditional statements if-elif0else
username="admin"
password="admin"
if username=="admin" and password=="admin":
    print("login successful")
else:
    print("login failed")

#to check multiple condition we use elif
weather=input ("Enter weather name summer/rain/winter")
if weather=="summer":
    print("Keep Air Conditioner ON")
elif weather=="rain":
    print("Stay Home")
else:
    print("Keep Heater ON")

#data structure list, tuple, dictionary,set
# list
# my_list=("Galeed", 12,"Nigeria", 1,65,True)       
print(my_list)

#data structure list, tuple, dictionary,set
#tuple
#tuple
my_tuple=("Galeed", 12,"Nigeria", 1,65,True)
print(my_tuple)

#dictionary
my_dict={
    "name":"Galeed", "age":12,"student":True
}
print(my_dict)
#set
my_set={1,1,1,3,4,5,6,7,8}
print(myset) 