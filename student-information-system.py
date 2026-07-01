name=[""]*3
age=[""]*3
course=[""]*3

for i in range(3):
    name[i]=input("Enter your name:")
    age[i]=int(input("Enter your age:"))
    course[i]=input("Enter you course name: ")
for i in range(3):
    print("student "+str(i+1)+" is by names of "+name[i]+" with "+str(age[i])+" and course "+course[i])