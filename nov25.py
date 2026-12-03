# wap to find factorial of number (using for or while)

n =  int(input("take any num  :-   "))
fact=1
for i in range(1, n+1):
    fact*=i
print(fact)

# while
n =  int(input("take any num  :-   "))
fact = 1
i = 1
while(i<=n):
    fact*=i
    i+=1

print(fact)
    