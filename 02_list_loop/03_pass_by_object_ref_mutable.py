nums = [1, 2, 3, 4, 5]
nums_copy = nums
# shallow copy
nums_copy_2 = nums.copy()

print(nums, id(nums))
print(nums_copy, id(nums_copy))
print(nums_copy_2, id(nums_copy_2))
##########
# 0x000A [1,2,3,4,5]   <----- num
#                      <----- num_copy
##########

nums.append(6)
print(nums, id(nums))
print(nums_copy, id(nums_copy))

##########
# 0x000A [1,2,3,4,5,6]    <----- nums
#                         <----- nums_copy
##########

nums_copy.append(7)
print(nums, id(nums))
print(nums_copy, id(nums_copy))

nums = [10, 11, 12]
print(nums, id(nums))
print(nums_copy, id(nums_copy))
