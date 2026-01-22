# write a function to determine if the second string is anagram of first string 




def valid_anagram(str1,str2):
    fr1 = {}
    fr2 = {}

    for i in str1:
        fr1[i] = fr1.get(i,0) + 1
    for j in str2:
        fr2[j] = fr2.get(j,0) + 1

    for key in fr1:
        if key not in fr2:
            return False
        if fr2[key] != fr1[key]:
            return False
    return True        

    print(fr1)
    print(fr2)        




print(valid_anagram('awesome', 'awesom'))    