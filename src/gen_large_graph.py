"""Generates random adj graph"""

import random


def create_large_graph(nodes, edges, maxWeight):
    """
    creats a random adj graph based on probability.
    nodes takes an int and is number of nodes to create.
    edges takes a float between 0 and 1 and is used for chance of adj.
    maxWeight takes an int and controls how high an edge can cost.
    """
    adj = [[] for _ in range(nodes)]

    for u in range(nodes):
        for v in range(nodes):
            if u != v and random.random() < edges:
                weight = random.randint(1, maxWeight)
                adj[u].append((v, weight))
    return adj
