#4. Write a program to display a/b  where a and b are integers. If b=0, display infinite by handling the ‘ZeroDivisionErrorʼ
try:
 a=int(input("enter a number"))
 b=int(input("enter a number")) 
 print(a/b)
except ZeroDivisionError:
  print  ( f"infinite")
except ValueError:
  print("Please enter a valid integer")
