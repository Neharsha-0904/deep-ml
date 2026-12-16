import numpy as np
def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    x=[]
    for i in range(len(movies)):
        y=[]
        for j in range(len(tastes[0])):
            y.append(np.dot(movies[i],[tastes[k][j] for k in range(len(tastes))]))
        x.append(y)
    return x


    pass
