def longest_unique_substring(s):
    # s: a string
    # return an integer length
    d={}
    i,m=0,0
    for j in range(len(s)):
        if s[j] in d and d[s[j]]>=i:
            i=d[s[j]]+1
            
        d[s[j]]=j
        m=max(m,j-i+1)
    return m

    pass