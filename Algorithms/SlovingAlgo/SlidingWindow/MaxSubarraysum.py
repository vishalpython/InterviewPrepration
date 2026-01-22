# write a function called subarraysum which accept an array of integers called n.
# The function should calculate the maximum sum of n consecative element in the array


def subsum_array(arr,n):
    temp_sum = 0
    max_sum = 0
    for i in range(n):
        max_sum+=arr[i]
    temp_sum = max_sum
    for key in range(n,len(arr)):
        temp_sum = temp_sum - arr[key-n] + arr[key]
        max_sum = max(max_sum, temp_sum)
    print(max_sum)

subsum_array([2,6,9,2,1,8,5,6,3], 3)