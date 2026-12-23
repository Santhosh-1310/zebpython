nums = list(map(int, input("Enter the value:").split()))
maximum = nums[0]
for n in nums[1:]:
    maximum = n if n > maximum else maximum
print("Maximum:", maximum)