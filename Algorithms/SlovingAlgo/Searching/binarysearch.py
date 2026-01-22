
#Binary search is much faster from of search 
#Rather then eliminating one element at time ,you can eliminate half of the reamining element at the time
# Binary search only workes on sorted arrays

def search(arr,ele):
    start = 0
    end = len(arr)-1
    middle = (start+end)//2
    while arr[middle]!= ele and start<end:

        if arr[middle] > ele:
            end = middle - 1
        else:
            start = middle + 1
        middle = (start + end)//2
    if arr[middle] == ele:
        return middle 
    else:
        return -1        


    


print(search([1,2,3,4,5,6,7,8,9],10))    