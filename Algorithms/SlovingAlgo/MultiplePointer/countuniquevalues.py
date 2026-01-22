# accept a sorted array and count the unique values

def count_ubique_value(arr):
    left = 0
    
    for right in range(1,len(arr)):
        if arr[left] == arr[right]:
            right+=1
        elif arr[left]<arr[right]:
            left+=1

            arr[left] = arr[right]
            
    print(arr)            



count_ubique_value([1,1,1,2,2,3,4,4,5,6,10])    