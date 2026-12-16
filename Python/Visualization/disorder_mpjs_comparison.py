import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from Python.Similarity.mpjs import mpjs
def plot_heatmap(disorders,output,agg='mean'):
    names=list(disorders); matrix=np.array([[mpjs(disorders[a],disorders[b],agg) for b in names] for a in names])
    fig,ax=plt.subplots(figsize=(9,7)); im=ax.imshow(matrix,vmin=0,vmax=1,cmap='viridis')
    ax.set_xticks(range(len(names)),names,rotation=35,ha='right'); ax.set_yticks(range(len(names)),names)
    for i in range(len(names)):
        for j in range(len(names)): ax.text(j,i,f'{matrix[i,j]:.3f}',ha='center',va='center',color='black' if matrix[i,j]>.65 else 'white')
    fig.colorbar(im,ax=ax); ax.set_title('MPJS '+agg); fig.tight_layout()
    output=Path(output); output.parent.mkdir(parents=True,exist_ok=True); fig.savefig(output,dpi=300); plt.close(fig)
    np.savetxt(output.with_suffix('.csv'),matrix,delimiter=',',header=','.join(names))
    return matrix
