#syntax : list(filte(function,list))
def greater(num):
    if num>5:
        return True
    else:
        False
l=[1,2,3,44,2,332,99]
print(list(filter(greater,l)))