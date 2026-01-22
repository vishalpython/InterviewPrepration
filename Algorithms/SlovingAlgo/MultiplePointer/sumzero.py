#write a function called sum zero which accept a sorted array on integer 
# function should find first pair where sum zero

def sum_zero(arr):
  left = 0
  right = len(arr) -1 

  while right > left:
    sum_arr = arr[left] + arr[right]
    if sum_arr == 0:
       return arr[left] , arr[right]
    elif sum_arr > 0:
      right-=1
    elif sum_arr < 0:
      left+=1
 


print(sum_zero([-4,-3,-2,-1,0,1,2,3,10]))    