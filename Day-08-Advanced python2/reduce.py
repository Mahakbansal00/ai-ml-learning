from functools import reduce
 
multi = lambda a,b:a*b
l=[1,2,3,4]
val=reduce(multi,l)
print(val)