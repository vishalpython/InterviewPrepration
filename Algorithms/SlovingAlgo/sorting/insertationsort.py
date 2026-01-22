#Build up the sort by gradually creating a larger left half which is always sorted

#steps

# start by picking up second element in the array
# Now compare second element with the one before it and swap if necessary
# Continue to the next element and if it in the incorrect order iterate through the sorted portion(i.e left side)
# to place the elelment in the correct order
# repeat until the array is sorted


def insertation_sort(arr):
    breakpoint()
    for i in range(1,len(arr)):
        current_value = arr[i]
        j = i-1
        while j>=0 and arr[j] > current_value:
            
            arr[j+1]=arr[j]
            j-=1

        arr[j+1] = current_value    
    print(arr)               


insertation_sort([2,1,0,9,7,8])            