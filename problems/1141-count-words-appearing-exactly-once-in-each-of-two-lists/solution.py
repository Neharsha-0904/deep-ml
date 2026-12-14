def count_common_unique(list1, list2):
    # list1: list of strings
    # list2: list of strings
    # return an integer
    d1={}
    for i in list1:
        if i not in d1:
            d1[i]=1
        else:
            d1[i]+=1  
    d2={}
    for i in list2:
        if i not in d2:
            d2[i]=1
        else:
            d2[i]+=1
    c=0
    for i in d1.keys():
        if d1[i]==1 and d2[i] and d2[i]==1:
            c+=1
    return c
    pass