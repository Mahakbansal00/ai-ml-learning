def square(num):
    return num*num
l=[1,2,4]
#method 1
l1=[]
for items in l :
    l1.append(square(items))
print(l1)
#method 2 
l2=[]
print(list(map(square,l)))
