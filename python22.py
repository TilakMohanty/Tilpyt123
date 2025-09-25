# 1
# def square (x):
#     return x*x
# numbers=[1,2,3,4,5]
# squared=list(map(square,numbers))
# print(squared)


# 2
# def is_even (x):
#     return x%2==0
# numbers=[1,2,3,4,5,6]
# even_numbers=list(filter(is_even,numbers))
# print(even_numbers)


#3
# from functools import reduce
# def add(x,y):
#     return x+y
# numbers=[1,2,3,4,5]
# sum_numbers=reduce(add,numbers)
# print(sum_numbers)


#4
# try:
#     x=10/0
# except ZeroDivisionError:
#     print("x cannot divide by zero")
# finally:
#     print("program ended")


#5
# try:
#     num=int("abc")
#     result=10/0
# except ValueError:
#     print("x invalid number")
# except ZeroDivisionError:
#     print("x cannot divide by zero")
# finally:
#     print("done")
    
    
#6
try:
    f=open("data.txt")
except Exception as e:
    print("error:",e)
finally:
    print("file handling attepted")