# A sorting alogorithem where the largest values bubble a top 
# Start looping from with the veriable called i the end of the array toward begning 
# Start the inner loop with the veriable j from the begning untile i-1
# if arr[j] is greater than arr[j+1],swap those two values


def bubble_sort(arr):
    for i in range(len(arr),0,-1):
        no_swap = True
        for j in range(i-1):
            if arr[j]>arr[j+1]:
               arr[j],arr[j+1] = arr[j+1],arr[j]
               no_swap = False
        if no_swap:
            break       
    print(arr)           
            



print(bubble_sort([2,1,4,2,5,4,3,7,6,9,0]))    