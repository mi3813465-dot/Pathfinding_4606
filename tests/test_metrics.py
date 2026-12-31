from analysis.metrics import SearchMetrics


def test_metrics_reset():
    m = SearchMetrics(nodes_expanded=50, path_length=10)
    m.reset()
    assert m.nodes_expanded == 0
    assert m.path_length == 0