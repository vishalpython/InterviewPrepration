# Write a function called same, which accepts two arrays. The function should return true if 
# every value in the array has it's corresponding value squared in the second array. 
# The frequency of values must be the same
# same([1,2,3], [4,1,9]) // true
# same([1,2,3], [1,9]) // false
# same([1,2,1], [4,4,1]) // false (must be same frequency

def same(arr1, arr2):

    fr1 = {}
    fr2 = {}

    for i in arr1:
        fr1[i] = fr1.get(i,0) + 1
    for j in arr2:
        fr2[j] = fr2.get(j,0) + 1
    
    print(fr1)
    print(fr2)
    for i in fr1:
        if i**2 not in fr2:
            return False
        if fr2[i**2] != fr1[i]:
            return False
    return True                




print(same([1,1,3],[1,9,1]))