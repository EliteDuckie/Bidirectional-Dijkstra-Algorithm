"""Implements Dijkstra's algorithm for shortest-path calculations. Based on https://www.geeksforgeeks.org/dsa/dijkstras-shortest-path-algorithm-greedy-algo-7/"""

import heapq, sys


def dijkstra_heap(adj, src):
    """
    Returns array of shortest path. adj accepts an array of connected nodes and distace.
    src is the starting node
    """
    v = len(adj)

    if v <= 0:
        raise ValueError("No data provided")

    pq = []
    dist = [sys.maxsize] * v
    dist[src] = 0
    heapq.heappush(pq, (0, src))

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist


def dijkstra_array(adj, src):
    """
    Returns array of shortest path. adj accepts an array of connected nodes and distace.
    src is the starting node
    This version specifically uses an array
    """
    v = len(adj)

    if v <= 0:
        raise ValueError("No data provided")

    dist = [sys.maxsize] * v
    dist[src] = 0
    visisted = [False] * v

    for _ in range(v):
        u = min((d for d, vis in zip(dist, visisted) if not vis), default=None)
        if u is None:
            break

        uIndex = dist.index(u)
        visisted[uIndex] = True

        for neighbour, weight in adj[uIndex]:
            if dist[uIndex] + weight < dist[neighbour]:
                dist[neighbour] = dist[uIndex] + weight
    return dist
