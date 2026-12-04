nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(nums[0])
print(nums[-1])
print(nums[-2])

print("to the 2.:", nums[:2])
print("from the 2.:", nums[2:])
print("from the 2. to the 5.:", nums[2:5])
print("from the 1. to the 7.  step 2:", nums[1:7:2])
print("every second", nums[1::2])
print("reverse", nums[::-1])

nums_copy = nums[:]
print(nums_copy)
