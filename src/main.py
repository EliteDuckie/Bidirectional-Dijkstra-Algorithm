## Author: Ivan He & David Hume

import time
from dijkstra import dijkstra_heap, dijkstra_array
from gen_large_graph import create_large_graph
from bidirectional_dijkstra import bidirectional_dijkstra, monodirectional_dijkstra


def heap_example(adj, src):
    startTime = time.perf_counter()
    result = dijkstra_heap(adj, src)
    endTime = time.perf_counter()
    elapsedTime = endTime - startTime
    print("=== Heap example ===")
    print(f"\tTime taken {elapsedTime} in seconds\n")


def array_example(adj, src):
    startTime = time.perf_counter()
    result = dijkstra_array(adj, src)
    endTime = time.perf_counter()
    elapsedTime = endTime - startTime
    print("=== Array example ===")
    print(f"\tTime taken {elapsedTime} in seconds\n")


def bidirectional_example(adj, src, tgt):
    startTime = time.perf_counter()
    result = bidirectional_dijkstra(adj, src, tgt)
    endTime = time.perf_counter()
    elapsedTime = endTime - startTime
    print("=== Bidirectional Dijkstra example ===")
    print(f"\tTime taken {elapsedTime} in seconds\n")


def monodirectional_example(adj, src, tgt):
    startTime = time.perf_counter()
    result = monodirectional_dijkstra(adj, src, tgt)
    endTime = time.perf_counter()
    elapsedTime = endTime - startTime
    print("=== Monodirectional Dijkstra example ===")
    print(f"\tTime taken {elapsedTime} in seconds\n")


if __name__ == "__main__":
    print("Creating graphs and running examples")
    src = 0
    adj = create_large_graph(5000, 0.10, 20)
    adj2 = create_large_graph(5000, 0.50, 20)
    adj3 = create_large_graph(10000, 0.10, 20)
    adj4 = create_large_graph(10000, 0.50, 20)
    print("Ready.")

    print("Running Dijkstra examples")
    print("Graph created with 5000 nodes, 10% density, max weight 20")
    heap_example(adj, src)
    array_example(adj, src)

    print("Graph created with 5000 nodes, 10% density, max weight 20")
    heap_example(adj2, src)
    array_example(adj2, src)

    print("Graph created with 10000 nodes, 10% density, max weight 20")
    heap_example(adj3, src)
    array_example(adj3, src)

    print("Graph created with 10000 nodes, 50% density, max weight 20")
    heap_example(adj4, src)
    array_example(adj4, src)

    print("Running Bidirectional and Monodirectional Dijkstra examples")
    print("Graph created with 5000 nodes, 10% density, max weight 20")
    tgt = 553
    bidirectional_example(adj, src, tgt)
    monodirectional_example(adj, src, tgt)

    print("Graph created with 5000 nodes, 50% density, max weight 20")
    tgt2 = 3425
    bidirectional_example(adj2, src, tgt2)
    monodirectional_example(adj2, src, tgt2)

    print("Graph created with 10000 nodes, 10% density, max weight 20")
    tgt3 = 5425
    bidirectional_example(adj3, src, tgt3)
    monodirectional_example(adj3, src, tgt3)

    print("Graph created with 10000 nodes, 50% density, max weight 20")
    tgt4 = 5000
    bidirectional_example(adj4, src, tgt4)
    monodirectional_example(adj4, src, tgt4)
