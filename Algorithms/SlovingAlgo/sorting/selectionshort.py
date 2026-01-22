    # Similer to bubble sort , but insted of first placing larg values into sorted position
# it place small values into sorted position




def slection_short(arr):
    
    for i in range(len(arr)):
        lowest = i
        for j in range(i+1,len(arr)):
            print(i,j,lowest)
            if arr[lowest]>arr[j]:
                lowest = j
        arr[lowest],arr[i] = arr[i],arr[lowest]   
    return arr           



print(slection_short([3,2,1,4,3,6,9,7]))   
# [1,3,xx\]  