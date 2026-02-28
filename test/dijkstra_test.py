import pytest
from src.dijkstra import dijkstra_heap, dijkstra_array


def test_bad_input():
    src = 11
    adj = []
    with pytest.raises(ValueError):
        dijkstra_heap(adj, src)


def test_basic_dijkstra_heap():
    src = 0
    adj = [
        [[1, 4], [2, 8]],
        [[0, 4], [4, 6], [2, 3]],
        [[0, 8], [3, 2], [1, 3]],
        [[2, 2], [4, 10]],
        [[1, 6], [3, 10]],
    ]
    assert (dijkstra_heap(adj, src)) == [0, 4, 7, 9, 10]


def test_basic_dijkstra_array():
    src = 0
    adj = [
        [[1, 4], [2, 8]],
        [[0, 4], [4, 6], [2, 3]],
        [[0, 8], [3, 2], [1, 3]],
        [[2, 2], [4, 10]],
        [[1, 6], [3, 10]],
    ]
    assert (dijkstra_array(adj, src)) == [0, 4, 7, 9, 10]
