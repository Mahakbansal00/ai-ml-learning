#2. Write a program to input name, marks and phone number of a student and format it using the format function like below:
 #“The name of the student is Harry, his marks are 72 and phone number is 99999888”
name=input("enter your name ")
marks=input("enter your marks ")
phonenumber=input("enter your phonenumber")
a= "The name of the student is {} her marks are {} and phonenumber is {}".format(name,marks,phonenumber)
print(a)
#3. A list contains the multiplication table of 7. Write a program to convert it to vertical string of same numbers.7 14 . . .
for i in range(1,11):
    a=7*i
    print(a)
l=[(i*7) for i in range(1,11)]
print(l)
verti="\n".join
print(verti)
#4. Write a program to filter a list of numbers which are divisible by 5.
l1=[1,2,3,4,5,6,7,8,9,1,10,15,25,20]
a=filter(lambda a:a%5==0,l1)
print(list(a))

#5. Write a program to find the maximum of the numbers in a list using the reduce function.
from functools import reduce
l=[1,3,4,8,60,5]
c=reduce(max,l)
print(c)
#6. Run pip freeze for the system interpreter. Take the contents and create a similar vir tualenv.
"""
pip.freeze > name.txt
virtualene mahak
mahak\scripts\activate.ps1
pip install -r \req2.txt\
"""
