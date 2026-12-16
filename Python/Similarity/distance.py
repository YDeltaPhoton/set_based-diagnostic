import numpy as np
from .jaccard import jaccard_distance
def profile_distance_matrix(rows):
    d=np.zeros((len(rows),len(rows)))
    for i,a in enumerate(rows):
        for j in range(i): d[i,j]=d[j,i]=jaccard_distance(a,rows[j])
    return d
