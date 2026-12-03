
# TUPPLE

#tupple are used to store multiple item in single varible

# it is immutable /unchange

tupple = (1,5,8,10,"rahul",5.2)
print(tupple)

print(type(tupple))

tupple1 = ("rahul" ,"divya" , "vivek")

print("hello")
tup1 =(1)
tup2 =("rahul")
print(type(tup1))
print(type(tup2))


print("hello2")
tup1 =(1,)
tup2 =("rahul",)
print(type(tup1))
print(type(tup2))


tup3 = (1,2,3,4)
tup4 = (5,6,7,8)

tup5  = tup3 + tup4
print(tup5)

tup6 =(1,3,2,5,6,8)
el =3
print("index of element 3 " ,tup6.index(el))
print("Number of times the element  3 is repeated : " ,tup6.count(el))



print("hello5")
x = (1,5,6,8,9)

y = list(x)

y[2] = 3 

x = tupple(y)

# Wap  to check  list  contain a palindrone of  element or not 
#list1 = [1,2,3,2,1]

list1 = [1,2,3,2,1]

#print(len(list1))

list2 = list1.copy()
list2.reverse()
if list1 == list2:
    print("it is palindren")

else:
    print("it is not palindren")