def first_n_fibonacci(n):
    # Return a list of the first n Fibonacci numbers
    if n<=3:
        if n==0:
            return []
        elif n==1:
            return [0]
        elif n==2:
            return [0,1]
        else:
            return [0,1,1]
    x=[0,1,1]
    for i in range(3,n):
        x.append(x[-1]+x[-2])
    return x
    pass