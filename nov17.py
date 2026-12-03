num = int(input("enter a number"));
if num%2 ==0:
    print("even num")

else:
    print("odd num");

# wap to find the greatest of 3 number enter by the user 

X = int(input("ENTER YOUR X INPUT :"))
Y = int(input("ENTER YOUR Y  INPUT :"))
Z = int(input("ENTER YOUR Z INPUT  :"))


if (X>Y & X>Z):
    print("x is greater number")

elif Y>Z:
    print("Y is greater number")
else:
    print(" Z is greater number")


mark = float(input("Enter your mark"))
a = int(mark//10)
match a:
    case 9|10:
        print("A")
    case 8:
        print("B")

    case 7:
        print("C")
    case 6:
        print("D")

    case 5 :
         print("D")

    case _:
        print("fail")