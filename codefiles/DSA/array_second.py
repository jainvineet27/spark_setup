nums = [55, 32, 97, -55, 45, 88, 21]
#newlit =lsit(Set(nums))
print('---Approach 1-------------')
nums.sort()
print(nums[-2])


print('-----------Approach 2 -------')
nums = [55, 32, 97, -55, 45, 88, 21]
largest = float('-inf')
second = float('-inf')
for i in range(len(nums)):
    if nums[i] > largest:
        largest = nums[i]

for i in range(len(nums)):
    if nums[i] > second and largest != second:
        second = nums[i]
print(second)


print('------------- Approach 3 ----------')
nums = [55, 32, 97, -55, 45, 88, 21]
largest = float('-inf')
second = float('-inf')

for i in range(len(nums)):
    if nums[i] > largest:
        second = largest
        largest = nums[i]

    elif nums[i] > second and nums[i] != largest:
        second = nums[i]
'''
Agar naya number largest se bada nahi hai, 
toh hum check karte hain ki kya wo second se bada hai?
2nd case Agar wo second se bada hai aur
largest ke barabar nahi hai, toh hum use naya second
bana dete hain (second = nums[i]).
'''

print(largest, second)
