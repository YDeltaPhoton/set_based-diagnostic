import numpy as np
from scipy.optimize import minimize
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from Python.Similarity.distance import profile_distance_matrix
def sammon_mapping(d,maxiter=300):
    n=len(d)
    if n==1: return np.zeros((1,2)),0.
    i,j=np.triu_indices(n,1); target=d[i,j]
    if not len(target) or np.any(target<=0): raise ValueError('Distinct profiles required')
    h=np.eye(n)-np.ones((n,n))/n
    v,u=np.linalg.eigh(-.5*h@(d*d)@h)
    y=u[:,-2:]*np.sqrt(np.maximum(v[-2:],0))
    y+=np.random.default_rng(235).normal(0,1e-7,y.shape)
    def objective(flat):
        z=flat.reshape(n,2); delta=z[i]-z[j]; dist=np.linalg.norm(delta,axis=1); diff=dist-target
        e=np.sum(diff**2/target)/target.sum()
        edge=delta*(2*diff/(target*np.maximum(dist,1e-12)*target.sum()))[:,None]
        g=np.column_stack([np.bincount(i,weights=edge[:,k],minlength=n)-np.bincount(j,weights=edge[:,k],minlength=n) for k in range(2)])
        return e,g.ravel()
    opt=minimize(objective,y.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':maxiter})
    return opt.x.reshape(n,2),float(opt.fun)
def plot_sammon(disorders,output):
    rows=sorted(set().union(*disorders.values()),key=lambda p:(len(p),tuple(sorted(p))))
    if not rows or len(rows)>600: raise ValueError('Select 1–600 distinct profiles')
    y,stress=sammon_mapping(profile_distance_matrix(rows))
    fig,ax=plt.subplots()
    for name,profiles in disorders.items():
        idx=[i for i,p in enumerate(rows) if p in profiles]; ax.scatter(y[idx,0],y[idx,1],label=name,alpha=.7)
    ax.legend(); ax.set_title(f'Jaccard Sammon projection (stress={stress:.4f})'); ax.set_xlabel('Dimension 1'); ax.set_ylabel('Dimension 2')
    output=Path(output); output.parent.mkdir(parents=True,exist_ok=True); fig.savefig(output,dpi=300,bbox_inches='tight'); plt.close(fig)
    return stress
