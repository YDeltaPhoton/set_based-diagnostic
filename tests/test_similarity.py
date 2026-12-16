import pytest
from Python.Similarity.jaccard import jaccard_similarity
from Python.Similarity.mpjs import mpjs
from Python.Visualization.disorder_mpjs_comparison import plot_heatmap
from Python.Visualization.disorder_sammon_cluster import plot_sammon
def test_jaccard():
    assert jaccard_similarity('ab','bc')==pytest.approx(1/3)
    assert jaccard_similarity([],[])==1
def test_mpjs():
    assert mpjs([{'a'},{'b'}],[{'a'}])==1
def test_plots(tmp_path):
    d={'X':{frozenset('ab'),frozenset('bc')},'Y':{frozenset('ac')}}
    plot_heatmap(d,tmp_path/'heat.png')
    assert plot_sammon(d,tmp_path/'sammon.png')>=0
    assert (tmp_path/'heat.png').exists() and (tmp_path/'sammon.png').exists()
