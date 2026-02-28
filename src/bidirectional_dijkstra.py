"""Implements Bidirectional Dijkstra's algorithm for shortest-path calculations."""

import heapq
import sys


def monodirectional_dijkstra(adj, src, tgt):
    """
    Standard Dijkstra's algorithm to compute shortest paths from a source node.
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
    return dist[tgt]


def bidirectional_dijkstra(adj, src, tgt):
    """
    Computes the shortest path from source (src) to target (tgt) using Bidirectional Dijkstra.

    This algorithm runs TWO Dijkstras at the same time:
    1. Forward Search: Starts at 'src' and tries to reach 'tgt'.
    2. Backward Search: Starts at 'tgt' and tries to reach 'src' (going backwards).

    The goal is to stop when they meet in the middle, which saves time.

    Args:
        adj: List of lists, where adj[u] contains lists or tuples [neighbor, weight]
        src: Source node index
        tgt: Target node index

    Returns:
        int: Shortest distance, or -1 if no path exists.
    """

    # If source and target are the same, dstance is zero
    if src == tgt:
        return 0

    # Check for valid input
    n = len(adj)
    if n == 0 or src >= n or tgt >= n:
        raise ValueError("Invalid node index or empty graph")

    # Initialize Forward and Backward structures

    # Forward Search
    # We keep track of distances (set to infinity initially), priority queue, and visited nodes
    dist_fwd = [sys.maxsize] * n
    pq_fwd = []
    visited_fwd = set()

    # Backward Search
    # We keep track of distances (set to infinity initially), priority queue, and visited nodes
    dist_bwd = [sys.maxsize] * n
    pq_bwd = []
    visited_bwd = set()

    # Set starting conditions

    # The distance from Source to Source is 0.
    dist_fwd[src] = 0
    heapq.heappush(pq_fwd, (0, src))

    # The distance from Target to Target is 0.
    dist_bwd[tgt] = 0
    heapq.heappush(pq_bwd, (0, tgt))

    # This variable will hold the best path found so far
    # Initialize to infinity until we find a valid path
    # We will update this whenever we find a meeting point
    best_path = sys.maxsize

    # Main Loop: Continue until one of the queues is empty
    while pq_fwd and pq_bwd:
        # --- FORWARD STEP ---
        # Extract the node with the smallest distance
        d_f, u_f = heapq.heappop(pq_fwd)

        # If this distance is greater than the recorded shortest distance, skip processing
        if d_f > dist_fwd[u_f]:
            pass
        else:
            visited_fwd.add(u_f)

            # We check if this node has been visited by the Backward Search
            if u_f in visited_bwd:
                connection_cost = dist_fwd[u_f] + dist_bwd[u_f]

                # If this path is better than the best found so far, update it
                if connection_cost < best_path:
                    best_path = connection_cost

            # Loop through neighbors to expand the search for improving distances
            for v, w in adj[u_f]:
                if dist_fwd[u_f] + w < dist_fwd[v]:
                    dist_fwd[v] = dist_fwd[u_f] + w
                    heapq.heappush(pq_fwd, (dist_fwd[v], v))

        # --- BACKWARD STEP ---
        # Extract the node with the smallest distance
        d_b, u_b = heapq.heappop(pq_bwd)

        # If this distance is greater than the recorded shortest distance, skip processing
        if d_b > dist_bwd[u_b]:
            pass
        else:
            visited_bwd.add(u_b)

            # We check if this node has been visited by the Forward Search
            if u_b in visited_fwd:
                connection_cost = dist_fwd[u_b] + dist_bwd[u_b]

                # If this path is better than the best found so far, update it
                if connection_cost < best_path:
                    best_path = connection_cost

            # Loop through neighbors to expand the search for improving distances
            for v, w in adj[u_b]:
                if dist_bwd[u_b] + w < dist_bwd[v]:
                    dist_bwd[v] = dist_bwd[u_b] + w
                    heapq.heappush(pq_bwd, (dist_bwd[v], v))

        # --- TERMINATION CONDITION ---
        # Stop early if the path we found is already shorter
        # than the minimum possible distance left in the queues.
        if pq_fwd and pq_bwd:
            # Shortest distance from start to edge
            min_fwd_in_queue = pq_fwd[0][0]
            # Shortest distance from target to edge
            min_bwd_in_queue = pq_bwd[0][0]
            # If the best path found is less than or equal to the sum of these two, we can stop
            if best_path <= min_fwd_in_queue + min_bwd_in_queue:
                return best_path

    # --- FINAL RESULT ---
    # If we found a valid path, return its length
    if best_path != sys.maxsize:
        return best_path
    else:
        # If best_path is still infinity, it means src and tgt are not connected.
        return -1
