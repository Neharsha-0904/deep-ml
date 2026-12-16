def binary_search_closest(arr, target):
    # arr is sorted in non-decreasing order
    # return an integer index (or -1 for empty arr)
    if len(arr)==0:
        return -1
    l,h=0,len(arr)-1
    while l<=h:
        m=l+(h-l)//2
        if arr[m]==target:
            return m
        elif target>arr[m]:
            l=m+1
        else:
            h=m-1
    if l>=len(arr):
        return len(arr)-1
    if h<=0:
        return 0
    if abs(arr[l]-target)<abs(arr[h]-target):
        return l 
    return h
    
   

    pass