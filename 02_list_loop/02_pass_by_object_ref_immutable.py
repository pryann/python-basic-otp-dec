num = 1000
num_copy = num

print(num, id(num))
print(num_copy, id(num_copy))
##########
# 0x000A 1000   <----- num
#               <----- num_copy
##########

num = 990
print(num, id(num))
print(num_copy, id(num_copy))
##########
# 0x000A 1000
#               <----- num_copy
##########
# 0x000B 990    <----- num
##########

a = 10000000
b = 10000000

print(id(a))
print(id(b))

# small integer caching : -5..256
