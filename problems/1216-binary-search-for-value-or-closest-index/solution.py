def binary_search_closest(arr, target):
    # arr is sorted in non-decreasing order
    # return an integer index (or -1 for empty arr)
    if len(arr)==0:
        return -1
    l,h=0,len(arr)-1
    m=l+(h-l)//2
    while l<=h:
        if arr[m]==target:
            return m
        elif target>arr[m]:
            l=m+1
        else:
            h=m-1
        m=l+(h-l)//2
    if m<0:
        return 0
    return m

    pass