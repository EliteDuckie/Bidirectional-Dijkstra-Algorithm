import pytest
from src.bidirectional_dijkstra import bidirectional_dijkstra


def test_basic_monodirectional():
    """
    Tests the monodirectional algorithm on a simple graph.
    Expected Distances from Node 0: [0, 4, 7, 9, 10]
    """
    src = 0
    adj = [
        [[1, 4], [2, 8]],  # Node 0
        [[0, 4], [4, 6], [2, 3]],  # Node 1
        [[0, 8], [3, 2], [1, 3]],  # Node 2
        [[2, 2], [4, 10]],  # Node 3
        [[1, 6], [3, 10]],  # Node 4
    ]

    # Check path to Node 1 (Expected: 4)
    assert bidirectional_dijkstra(adj, src, 1) == 4

    # Check path to Node 2 (Expected: 7)
    assert bidirectional_dijkstra(adj, src, 2) == 7

    # Check path to Node 3 (Expected: 9)
    assert bidirectional_dijkstra(adj, src, 3) == 9

    # Check path to Node 4 (Expected: 10)
    assert bidirectional_dijkstra(adj, src, 4) == 10


def test_bad_input():
    # Test valid source but target is out of bounds
    src = 0
    tgt = 11
    adj = [[[1, 1]]]
    with pytest.raises(ValueError):
        bidirectional_dijkstra(adj, src, tgt)

    # Test empty graph
    src = 0
    tgt = 1
    adj = []
    with pytest.raises(ValueError):
        bidirectional_dijkstra(adj, src, tgt)


def test_basic_bidirectional():
    """
    Tests the bidirectional algorithm using the same graph as the uni-directional tests.
    Expected Distances from Node 0: [0, 4, 7, 9, 10]
    """
    src = 0
    adj = [
        [[1, 4], [2, 8]],  # Node 0
        [[0, 4], [4, 6], [2, 3]],  # Node 1
        [[0, 8], [3, 2], [1, 3]],  # Node 2
        [[2, 2], [4, 10]],  # Node 3
        [[1, 6], [3, 10]],  # Node 4
    ]

    # Check path to Node 1 (Expected: 4)
    assert bidirectional_dijkstra(adj, src, 1) == 4

    # Check path to Node 2 (Expected: 7)
    assert bidirectional_dijkstra(adj, src, 2) == 7

    # Check path to Node 3 (Expected: 9)
    assert bidirectional_dijkstra(adj, src, 3) == 9

    # Check path to Node 4 (Expected: 10)
    assert bidirectional_dijkstra(adj, src, 4) == 10


def test_same_node():
    """Distance from start to start should be 0"""
    src = 0
    tgt = 0
    adj = [[[1, 4]], [[0, 4]]]
    assert bidirectional_dijkstra(adj, src, tgt) == 0


def test_disconnected_graph():
    """If nodes aren't connected, should return -1"""
    src = 0
    tgt = 2
    # Node 0 and 1 are connected. Node 2 is floating alone.
    adj = [[[1, 5]], [[0, 5]], []]
    assert bidirectional_dijkstra(adj, src, tgt) == -1
