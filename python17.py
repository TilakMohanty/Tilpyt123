#1
# # my_list=[1,2,3,4]
# my_tuple=tuple(my_list)
# print(my_tuple)
# print(type(my_tuple))


#2
# my_tuple=(5,6,7)
# my_list=list(my_tuple)
# print(my_tuple)
# print(type(my_tuple))


# 3
# my_list=[1,2,2,3,3,4]
# my_set=set(my_list)
# print(my_set)
# print(type(my_set))


# 4
# my_set={10,20,30}
# my_list=list(my_set)
# print(my_list)


# 5
# std={'name':'john','age':20,'grade':'A'}
# key_list=list(std.keys())
# print(key_list)


# 6
# std={'name':'john','age':20,'grade':'A'}
# values_list=list(std.values())
# print(values_list)


# 7
# std={'name':'john','age':20}
# items_list=list(std.items())
# print(items_list)


# 8
# import array
# numbers=array.array('i',[1,2,3,4,5])
# print(numbers)


# 9
# import array
# floats=array.array('f',[1,2,3,4,5])
# print(floats)


# 10
# import array
# nums=array.array('i',[10,20,30,40])
# print(nums[0])
# print(nums[2])


# 11
# import array
# nums=array.array('i',[10,20,30,40,50])
# print(nums[1:4])
# print(nums[::-1])


# 12
import array
nums=array.array('i',[1,2,3])
nums.append(4)
print(nums)