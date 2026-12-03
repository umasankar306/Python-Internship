def sum(a,b):
    c =a+b

res = sum(2,4)
print(res)


def sum(a,b):
    print(a+b)

sum(2,4)


# function  have  two type   one is user defind function , and another is buit in function

# buit in function have like  print,range ,type of function


# waf to caculate avg of 3 no ?

def  avg(a,b,c):
    c= (a+b+c)/3
    return c
res = avg(2,4,6)
print(res)

# wap to print the length of list ?  
#waf  to convert usd to inr
#waf to print the element of list in a single line(list is parameter)

# def  le(a):
#      c=len(a)
#      return c

# a=[1,2,3,4]
# res = le(a)
# print(c)

def le(a):
    c = len(a)
    return c

a = [1, 2, 3, 4]
print(le(a))


def convert(doller):
    rupee = doller*93
    return rupee
x = convert(500)

print(x)


def printing(lis):
    for i in lis:
        print(i,end=" ")

lis =[1,2,3,4,5]
print(printing(lis))