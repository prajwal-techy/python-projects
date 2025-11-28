"""print(" Ellrigu namsakara!")

# int
a=10

# float
b=23.4

# strimg
c="sarvajith"

# bool
is_result=True

print(a)
print(b)
print(c)
print(is_result)

# illustrate input() method

n=input()
print(n)

# how to find the datatype using type

a=10
print(type(a))

# illustrate type casting

a=int(12.2)
print(a)

b=bool(-10)
print(b) # a bool always considers 0 as fale rst all decimal value incling 1 consiers as true

# arithmetic operators

a=5
b=5
print(a/b)  

a=3
b=2
print(a//b)

# retaltion operator

a=10
b=20
print(a>b) and (b<a)
print(4!=4)
print(4<3) and (89<90)           # AND= returns true of both lhs and rhs are tre
                                 # Or=returns true if either one input is true
                                 # not=opposite of the ans

print(6<3) and (4<7)    

# string methods

a="SARVAJITH"
print(a.lower())

b="sarvajith"
print(b.upper())

c="sarvajith"
print(c.capitalize())              # capitalize is used to capitalise the first word     

# conditional statments

cgpa= float(input("enter ur cgpa: "))

if cgpa>7:
    print("you are eligible for nxt CIE")
elif cgpa<7 and cgpa>6.5:
    print("you are in the waitlist")    
else:
    print("you atre not qualified")


# while loop

count=0

while count<5:
    print(count)
    count=count+1

# for loop                                   range(): it holds
for i in range(1,10):
    print(i,end=" ")

fruits=["apple","banana","grapes"]

for index,fruit in enumerate(fruits):
    print(index, fruit)

# continue statments:
1.continue: skip to the next itereation
2.break: stop the loop immediately
3.exit:direct exit from the code
    
for i in range(5):
    print(i)
    if i==2:
        break

# function call

def greet(name):
    print(f"welcome,{name}")

names={"prajwal", "sarvajith","leevanth reddy"}    
for name in names:

   greet(name)

# hw write a program to greet the people with their ids




class party:
    def __init__(self,name,id):
        self.name=name
        self.id=id

    def greet(self) :
        print(f"####jss science and technology ####\n ___welcome to student freshers party___\n{self.name} : {self.id}")   

s1=party("sarvajith","UU2532151")  
s2=party("prajwal","UU255485") 
s1.greet()     
s2.greet()

# python methods:


array=[0,1,2,3]
strings=["a","b","c"]

print(array[0])
array[0]=8

print(array)

array.append(10)
print(array)

# dictionary

my_dict={
               "name":"alice",
               "age":30
}

print(f"original dictinary : ",my_dict)

# accesing age:
print(my_dict["age"])

# object oriented programming:

class car:
    def __init__(self,brand,price,colour):
        self.brand=brand
        self.price=price
        self.colour=colour

    def info(self):
        print(f"brand={self.brand}\n price={self.price}\n colour={self.colour}" )    

class sports_car(car):

# http method and rest api

1.get- fetching data
2.post-create new data
3.put-update existing data
4.delete-remove data

example rest api for users:

1.get/users-
2.post

def hello():
    print("hello")                              

print(type(hello))    


fast api is the popular framework in the backend nowadays"""










          

    


