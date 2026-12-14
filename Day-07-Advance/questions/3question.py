#3. Write a list comprehension to print a list which contains the multiplication table of a user entered number
user=int(input("enter a number"))
t=[i*user for i in range(1,11)]
print(t)
with open("/Users/mahak/Desktop/ai-ml-learning/Day-07-Advance/questions/Tables.txt","a")as f:#a is append mode
    f.write(str(t))
    f.write('\n')
#List comprehension se 1–10 tak ke numbers ke squares ki list banao. Output [1, 4, 9, 16, ...100] aana chahiye.
s=[i*i for i in range(1,11)]
print(s)
#list comprehension se 1–20 tak ke sirf even numbers ke squares ki list banao.
even=[i*i for i in range(1,21)if i%2==0]
print(even)
