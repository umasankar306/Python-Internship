
# t = [1,2,3,4,5]
# t.reverse()
# print(t)


student = {
"name":"ram",
"age":18,
"city":"bbsr"
}

print(student["name"])
print(student)



student ={"name":"rahul",
          "age"  : 25 ,
          
          "subject" : {
              "phy": 60,
              "chem":70,
              "math": 80

        
          }
}

print(student["subject"]["phy"]
      )
student["city"] = "bbsr"

print(student
      )

print(student["subject"]["phy"])

print(student.keys())

# update 
 
student.update({"branch": "cse"})
print(student.keys())

student.update({"branch":"EEE" , "ROLL":55})
print(student.keys())


student.get("name")

print(student["name"])

#print(student["cigggggty"])


print(student.get("cdfddfity"))

print(student.keys())
