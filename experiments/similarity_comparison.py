from pathlib import Path
from Python.Similarity.data import load_disorders
from Python.Visualization.disorder_mpjs_comparison import plot_heatmap
from Python.Visualization.disorder_sammon_cluster import plot_sammon
from Python.Baseline.mpcs import mpcs
from Python.Similarity.mpjs import mpjs
def main():
    root=Path(__file__).resolve().parents[1]
    d=load_disorders(sorted((root/'data').glob('*.csv')))
    for agg in ('mean','max'): plot_heatmap(d,root/'results'/f'mpjs_{agg}.png',agg)
    pair={n:d[n] for n in ('schizophrenia','schizophreniform_disorder')}
    print('MPCS',mpcs(*pair.values()),'MPJS',mpjs(*pair.values()))
    print('Sammon stress',plot_sammon(pair,root/'results'/'sammon.png'))
if __name__=='__main__': main()
