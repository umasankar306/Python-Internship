
#Hello

def showname(a,b,/,*,c,d):
     print("sum of  4 number :", a+b+c+d)

showname(10,20,c=30,d=40)



def sum(a,b,/,*,c,d):
     return a+b+c+d

print(sum(20,30,c=10,d=40))