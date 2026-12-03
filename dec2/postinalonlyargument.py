# postinal only argument


# it take only positional argument
# def showname(name,/):
#     print("hello",name)

# showname(name="uma")



# it only take positional  argument
def showname(name,/):  #  (name ,roll)  <--  it   name , roll  call parameter
     print("hello",name)

showname("uma")  #  ("uma")  "uma "  ->  is called argument



#  it take only  key value argument
def showname(*,name):
     print("hello",name)

showname(name ="uma")


# combine of postional only  and key word only

def showname(fname,/,*,lname):
     print("hello",fname,lname)

showname("uma",lname="sankar")