thislist =[5,4,2,1]


thislist.append(3)
print(thislist)

thislist.sort()
print(thislist)

thislist.sort(reverse=True)
print(thislist)


thislist.insert(2,10)
print(thislist)

# remove the value 
thislist.remove(10)
print(thislist)

# pop    only  remove  index 
thislist.pop(2)
print(thislist)

# it  show number of count
print(thislist.count(2))

# telling  the index value
print(thislist.index(5))

x = thislist.copy()
print(x)

print("hello")
x.remove(5)
print(x)
print(thislist)

print("hello1")
a = [1,2,3]
b = [4,5,6]
a.extend(b)
print(a)

print("hello2")
abc =[1,2,3,4,5,6,7,8,9]
abc.clear()
print(abc)
abc.append(3)
print(abc)



list1 = [1,2,3]
list2 =[4,5,6]

list1.extend(list2)
print(list1)


print("hello3")

list1 =[1,5,6]
list2 =[7,8,10]

list3 =list1 +list2

print(list3)



movie =[]


for i in range(3):
    movie = input("NAME OF FEV MOVIE")

movie.append(movie)
print("your 3 movie",movie)
    

 #wap to ask the user to enter the name of thier 3 favorite movie & store them in list