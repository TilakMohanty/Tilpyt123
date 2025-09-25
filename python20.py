# 1
# import numpy as np
# arr1=np.array([1,2,3,4,5]) 
# print(arr1)


# 2
# import numpy as np
# arr2=np.array([[1,2,3],[4,5,6]]) 
# print(arr2)


# 3
# import array
# a=array.array('i',[1,2,3])
# b=array.array('i',[4,5,6])
# result=array.array('i',[a[i]+b[i] for i in range(len(a))])
# print(result)


# 4
# import numpy as np
# a=np.array([1,2,3])
# b=np.array([4,5,6])
# result=a+b
# print(result)


# 5
# import numpy as np
# arr=np.array([1,2,3,4,5])
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)


# 6
# import numpy as np
# print(np.zeros(5))
# print(np.ones(5))
# print(np.arange(1,10,2))


# 7
# import numpy as np
# arr=np.array([10,20,30,40,50])
# print(arr[0])
# print(arr[-1])
# print(arr[1:4])


# 8
# def greet_user(name="guest"):
#     print("hello,",name)
# greet_user()
# greet_user("hero")
    
    
# 9
# def add(a,b):
#     print("sum is:",a+b)
# add(5,10)
     
     
# 10
# def introduce(name,age):
#     print(f"my name is {name}& i am {age}years old")
# introduce (age=29,name="sam")


# 11
# def greet (name="sam"):
#     print("hello,",name)
# greet()
# greet("sam")


# 12
# def mul(a,b):
#         print("mul is:",a*b)
# mul(5,10)


# 13
# def check_even_odd(number):
#     if number % 2 == 0:
#         print(f"{number} is an even number.")
#     else:
#         print(f"{number} is an odd number.")
# check_even_odd(4)
# check_even_odd(7)


# 14
# a = 10
# b = 25
# c = 15
# def largest_of_three(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
# print(f"The largest of {a}, {b}, and {c} is: {largest_of_three(a, b, c)}")


# 15
# def rev(x):
#     return x[::-1]
# n=rev("sai")
# print(n)


# 16
# def fac(x):
#     n=1
#     for i in range(1,x+1):
#      n*=i
#     print(n)
# fac(4)       